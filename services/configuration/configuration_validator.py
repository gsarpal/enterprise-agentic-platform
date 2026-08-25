from runtime.execution_context import ExecutionContext
from pathlib import Path
import yaml
import logging

class ConfigurationValidator:
    def __init__(self, execution_context: ExecutionContext, logger: logging.Logger):
        self.execution_context = execution_context
        self.logger = logger

# Read the configuration

    def _read_platform(self):
        platform_path=Path(__file__).parent.parent.parent / "configuration" / "platform.yaml"

        if not platform_path.exists():
            raise FileNotFoundError(f"Platform configuration not found: {platform_path}")

        # Read the platform configuration

        with open(platform_path,"r") as f:
            platform_config = yaml.safe_load(f)

        return platform_config
        
    def _read_application(self, app_name):
        application_path = (
            self.configuration_path
            / "applications"
            / app_name
            / f"{app_name}_config.yaml"
        )

        if not application_path.is_file():
            raise FileNotFoundError(
                f"Application configuration not found: {application_path}"
            )

        with open(application_path, "r") as f:
            application_config = yaml.safe_load(f)

        return application_config

    def _read_application_policy(self, app_name):
        policy_path = (
            self.configuration_path
            / "applications"
            / app_name
            / f"{app_name}_policy.yaml"
        )

        if not policy_path.is_file():
            raise FileNotFoundError(
                f"Application policy not found: {policy_path}"
            )

        with open(policy_path, "r") as f:
            application_policy = yaml.safe_load(f)

        return application_policy

    def _read_workflow(self, app_name, workflow_name):
        workflow_path = (
            self.configuration_path
            / "applications"
            / app_name
            / "workflows"
            / f"{workflow_name}_config.yaml"
        )

        if not workflow_path.is_file():
            raise FileNotFoundError(
                f"Workflow configuration not found: {workflow_path}"
            )

        with open(workflow_path, "r") as f:
            workflow_config = yaml.safe_load(f)

        return workflow_config

    def _read_workflow_policy(self, app_name, workflow_name):
        policy_path = (
            self.configuration_path
            / "applications"
            / app_name
            / "workflows"
            / f"{workflow_name}_policy.yaml"
        )

        if not policy_path.is_file():
            raise FileNotFoundError(
                f"Workflow policy not found: {policy_path}"
            )

        with open(policy_path, "r") as f:
            workflow_policy = yaml.safe_load(f)

        return workflow_policy

    def read_configuration(self):

        self.logger.info("The Configuration Validation has started.")


        platform_config = self._read_platform()
        application_config = self._read_application(self.execution_context.request.app_name)
        application_policy = self._read_application_policy(self.execution_context.request.app_name)
        workflow_config = self._read_workflow(self.execution_context.request.app_name, self.execution_context.request.workflow_name)
        workflow_policy = self._read_workflow_policy(self.execution_context.request.app_name, self.execution_context.request.workflow_name)

        return {
            "platform": platform_config,
            "application": application_config,
            "application_policy": application_policy,
            "workflow_config": workflow_config,
            "workflow_policy": workflow_policy,
        }

        