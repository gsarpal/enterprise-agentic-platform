from runtime.execution_context import ExecutionContext
from runtime.agent_context import AgentContext
from services.configuration.configuration_validator import ConfigurationValidator
from services.ContextCreation.AgentContextCreation import AgentContextCreation
from services.logging.logging import LoggingService
import logging
from services.orchestration.workflow_executor import WorkflowExecutor
import yaml

class Orchestrator:
    def __init__(self, execution_context: ExecutionContext, logger: logging.Logger):
        self.execution_context = execution_context
        self.logger = logger
        #self.agent_context = agent_context
        self.configuration_validator = ConfigurationValidator(self.execution_context, self.logger)

    def _check_configuration(self):

        try:
            configuration_validator = self.configuration_validator.read_configuration()

            if not configuration_validator:
                raise ValueError("Configuration validation returned None. Please check the configuration files.")

            self._read_agent_context(configuration_validator)
        except (FileNotFoundError, ValueError, yaml.YAMLError) as e:

            return {
                "status": "error",
                "message": f"Configuration validation failed: {str(e)}"
            }

    def _read_agent_context(self, configuration_validator) -> AgentContext:
        self.agent_context_creation = AgentContextCreation(self.execution_context, self.configuration_validator, self.logger)
        try:
            agent_context = self.agent_context_creation.create_agent_context()

            if not agent_context:
                raise ValueError("Agent context creation returned failed.")

        except (FileNotFoundError, ValueError, yaml.YAMLError) as e:
            return {
                "status": "error",
                "message": f"Agent context creation failed: {str(e)}"
            }

        return agent_context

    def orchestrate(self):

        configuration_result = self._check_configuration()

        if configuration_result and configuration_result.get("status") == "error":
            return configuration_result

        self.logger.info("Configuration validator has completed.")

        agent_context = self._read_agent_context(self.configuration_validator)

        if agent_context and isinstance(agent_context, dict) and agent_context.get("status") == "error":
            return agent_context 

        self.logger.info("Agent Context has been created successfully.")

        # calling the workflow executor

        workflow_executor = WorkflowExecutor(agent_context, self.logger)

        wf_run_status = workflow_executor.workflow_executor()

        if wf_run_status:
            self.logger.info(f"Workflow {self.execution_context.workflow_name} execution successful")
        else:
            self.logger.error(f"Workflow {self.execution_context.workflow_name} execution failed")

        return wf_run_status