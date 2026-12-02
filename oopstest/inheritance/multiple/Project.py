class Project:
    def __init__(self,project_name,client_name,project_manager):
        self.project_name=project_name
        self.client_name=client_name
        self.project_manager=project_manager
    
    def get_project_details(self):
        return f"Project name: {self.project_name}, Project manager: {self.project_manager},Client name:{self.client_name}"
