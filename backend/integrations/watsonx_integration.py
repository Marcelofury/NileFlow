"""
IBM watsonx Orchestrate Integration Module

This module handles all interactions with IBM watsonx Orchestrate,
including skill execution, workflow orchestration, and AI interactions.
"""

from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_cloud_sdk_core import ApiException
import requests
from typing import Dict, Any, List, Optional
from core.config import settings
import logging

logger = logging.getLogger(__name__)


class WatsonxOrchestrateClient:
    """Client for IBM watsonx Orchestrate API"""
    
    def __init__(self):
        """Initialize watsonx Orchestrate client"""
        self.api_key = settings.IBM_CLOUD_API_KEY
        self.orchestrate_url = settings.IBM_ORCHESTRATE_URL
        self.orchestrate_api_key = settings.IBM_ORCHESTRATE_API_KEY
        self.project_id = settings.IBM_WATSONX_PROJECT_ID
        
        # Initialize authenticator
        self.authenticator = IAMAuthenticator(self.api_key)
        
        # Get access token
        self.access_token = self._get_access_token()
        
        logger.info("✅ WatsonxOrchestrateClient initialized successfully")
    
    def _get_access_token(self) -> str:
        """Get IBM Cloud access token"""
        try:
            token_url = "https://iam.cloud.ibm.com/identity/token"
            headers = {"Content-Type": "application/x-www-form-urlencoded"}
            data = {
                "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
                "apikey": self.api_key
            }
            
            response = requests.post(token_url, headers=headers, data=data)
            response.raise_for_status()
            
            return response.json()["access_token"]
        except Exception as e:
            logger.error(f"❌ Failed to get access token: {str(e)}")
            raise
    
    def execute_skill(self, skill_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a watsonx Orchestrate skill
        
        Args:
            skill_name: Name of the skill to execute
            parameters: Parameters for the skill
            
        Returns:
            Skill execution result
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "skill": skill_name,
                "parameters": parameters,
                "project_id": self.project_id
            }
            
            # Execute skill
            response = requests.post(
                f"{self.orchestrate_url}/v1/skills/execute",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            result = response.json()
            logger.info(f"✅ Skill '{skill_name}' executed successfully")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Failed to execute skill '{skill_name}': {str(e)}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    def create_workflow(self, workflow_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new workflow in watsonx Orchestrate
        
        Args:
            workflow_config: Workflow configuration
            
        Returns:
            Created workflow details
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            workflow_config["project_id"] = self.project_id
            
            response = requests.post(
                f"{self.orchestrate_url}/v1/workflows",
                headers=headers,
                json=workflow_config
            )
            response.raise_for_status()
            
            result = response.json()
            logger.info(f"✅ Workflow created: {result.get('id')}")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Failed to create workflow: {str(e)}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    def execute_workflow(self, workflow_id: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a workflow
        
        Args:
            workflow_id: ID of the workflow to execute
            input_data: Input data for the workflow
            
        Returns:
            Workflow execution result
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "input": input_data,
                "project_id": self.project_id
            }
            
            response = requests.post(
                f"{self.orchestrate_url}/v1/workflows/{workflow_id}/execute",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            result = response.json()
            logger.info(f"✅ Workflow '{workflow_id}' executed successfully")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Failed to execute workflow '{workflow_id}': {str(e)}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    def list_skills(self) -> List[Dict[str, Any]]:
        """
        List available skills
        
        Returns:
            List of available skills
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}"
            }
            
            response = requests.get(
                f"{self.orchestrate_url}/v1/skills?project_id={self.project_id}",
                headers=headers
            )
            response.raise_for_status()
            
            skills = response.json().get("skills", [])
            logger.info(f"✅ Retrieved {len(skills)} skills")
            
            return skills
            
        except Exception as e:
            logger.error(f"❌ Failed to list skills: {str(e)}")
            return []
    
    def get_workflow_status(self, execution_id: str) -> Dict[str, Any]:
        """
        Get workflow execution status
        
        Args:
            execution_id: Execution ID
            
        Returns:
            Execution status
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}"
            }
            
            response = requests.get(
                f"{self.orchestrate_url}/v1/executions/{execution_id}",
                headers=headers
            )
            response.raise_for_status()
            
            return response.json()
            
        except Exception as e:
            logger.error(f"❌ Failed to get execution status: {str(e)}")
            return {
                "status": "error",
                "message": str(e)
            }


class WatsonxAIClient:
    """Client for IBM watsonx.ai (Granite models)"""
    
    def __init__(self):
        """Initialize watsonx.ai client"""
        self.api_key = settings.IBM_CLOUD_API_KEY
        self.url = settings.IBM_CLOUD_URL
        self.project_id = settings.IBM_WATSONX_PROJECT_ID
        
        self.authenticator = IAMAuthenticator(self.api_key)
        self.access_token = self._get_access_token()
        
        logger.info("✅ WatsonxAIClient initialized successfully")
    
    def _get_access_token(self) -> str:
        """Get IBM Cloud access token"""
        try:
            token_url = "https://iam.cloud.ibm.com/identity/token"
            headers = {"Content-Type": "application/x-www-form-urlencoded"}
            data = {
                "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
                "apikey": self.api_key
            }
            
            response = requests.post(token_url, headers=headers, data=data)
            response.raise_for_status()
            
            return response.json()["access_token"]
        except Exception as e:
            logger.error(f"❌ Failed to get access token: {str(e)}")
            raise
    
    def generate_text(
        self, 
        prompt: str, 
        model_id: str = "ibm/granite-13b-chat-v2",
        max_tokens: int = 500,
        temperature: float = 0.7
    ) -> str:
        """
        Generate text using watsonx.ai
        
        Args:
            prompt: Input prompt
            model_id: Model to use
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Returns:
            Generated text
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
            
            payload = {
                "model_id": model_id,
                "input": prompt,
                "parameters": {
                    "max_new_tokens": max_tokens,
                    "temperature": temperature,
                    "top_p": 0.9,
                    "top_k": 50
                },
                "project_id": self.project_id
            }
            
            response = requests.post(
                f"{self.url}/ml/v1/text/generation",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            result = response.json()
            generated_text = result["results"][0]["generated_text"]
            
            logger.info(f"✅ Text generated successfully ({len(generated_text)} chars)")
            
            return generated_text
            
        except Exception as e:
            logger.error(f"❌ Failed to generate text: {str(e)}")
            return f"Error generating text: {str(e)}"
    
    def analyze_intent(self, user_message: str) -> Dict[str, Any]:
        """
        Analyze user intent from message
        
        Args:
            user_message: User's message
            
        Returns:
            Intent analysis result
        """
        prompt = f"""Analyze the following user request and extract:
1. Intent (e.g., report_generation, email_send, approval_request, etc.)
2. Entities (e.g., dates, recipients, document types)
3. Required actions

User request: "{user_message}"

Respond in JSON format:
{{
    "intent": "intent_name",
    "confidence": 0.95,
    "entities": {{}},
    "actions": []
}}
"""
        
        try:
            response = self.generate_text(prompt, max_tokens=300, temperature=0.3)
            
            # Parse JSON response
            import json
            intent_data = json.loads(response.strip())
            
            logger.info(f"✅ Intent analyzed: {intent_data.get('intent')}")
            
            return intent_data
            
        except Exception as e:
            logger.error(f"❌ Failed to analyze intent: {str(e)}")
            return {
                "intent": "unknown",
                "confidence": 0.0,
                "entities": {},
                "actions": [],
                "error": str(e)
            }


# Initialize clients
watsonx_orchestrate = WatsonxOrchestrateClient()
watsonx_ai = WatsonxAIClient()
