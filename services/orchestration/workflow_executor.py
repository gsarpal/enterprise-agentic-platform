from services.ContextCreation.AgentContextCreation import AgentContextCreation
from services.llm.llm_service import LLMService
import networkx as nx
import logging

class WorkflowExecutor:
    def __init__(self, agent_context: AgentContextCreation, logger: logging.Logger):
            self.agent_context = agent_context
            self.agent_list = self.agent_context.agent_list
            self.agent_configs = self.agent_context.agent_configs
            self.agent_prompts = self.agent_context.agent_prompts
            self.platform_guardrails = self.agent_context.platform_guardrails
            self.application_policy = self.agent_context.application_policy
            self.workflow_policy = self.agent_context.workflow_policy
            self.workflow_config = self.agent_context.workflow_config
            self.logger = logger


    def _worklflow_traverse(self):
        steps = self.workflow_config["steps"]

        graph=nx.DiGraph()

          # Add all steps as nodes
        for step in steps:
              graph.add_node(step["id"],
              agent = step["agent"],
              consumes = step.get("consumes", []),
              produces = step.get("produces", [])
              )

        # Add dependency edges

        for step in steps:
              for dependency in step.get("depends_on", []):
                    if dependency not in graph:
                          self.logger.error(f"Step '{step['id']}' depends on "
                                                  f"unknown step '{dependency}'")
                          raise ValueError(
                        f"Step '{step['id']}' depends on "
                        f"unknown step '{dependency}'"
                    )

                    graph.add_edge(dependency, step["id"])


        # check for circular dependencies
        if not nx.is_directed_acyclic_graph(graph):
              self.logger.exception("Workflow contains circular dependencies.")
              raise ValueError("Workflow contains circular dependencies")

        return graph

    def _common_context(self):
          return {"workflow_config":self.workflow_config,
                  "workflow_policy":self.workflow_policy,
                  "application_policy":self.application_policy,
                  "platform_guardrails":self.platform_guardrails}

    def _agent_specific_context(self, agent_name):
          agent_config = self.agent_configs[agent_name]
          agent_prompt = self.agent_prompts[agent_name]

          return {"agent_config":agent_config,
                  "agent_prompt":agent_prompt}


    def workflow_executor(self):

          self.logger.info(f"Workflow - {self.workflow_config['workflow']['name']} execution has started.")
          wf_graph = self._worklflow_traverse()
          step_lst = nx.topological_sort(wf_graph)
          common_context = self._common_context()

          for step in step_lst:
                step_node = wf_graph.nodes[step]
                agent_name = step_node["agent"]
                consumes = step_node["consumes"]
                produces = step_node["produces"]
                agent_specific_context = self._agent_specific_context(agent_name)             

                try:
                      run_status = LLMService(agent_name, common_context,\
                                              agent_specific_context, consumes, produces, self.logger)

                except:
                      self.logger.exception(f"Agent {agent_name} execution failed")
                      raise ValueError("Agent execution failed") 

                self.logger.exception(f"Agent {agent_name} execution successfull")

          return True     
          