import os

def create_project(project_name):
    folders = ["src", "tests", "docs"]
    os.makedirs(project_name, exist_ok=True)
    
    for folder in folders:
        os.makedirs(os.path.join(project_name, folder), exist_ok=True)
        
    readme_path = os.path.join(project_name, "README.md")
    with open(readme_path, "w") as f:
        f.write(f"# {project_name}\n\nProject initialized with Dev Workflow Helper.\n")
        
    print(f"✅ Project '{project_name}' created successfully!")

if __name__ == "__main__":
    name = input("Enter your new project name: ").strip()
    if name:
        create_project(name)
    else:
        print("❌ Please enter a valid project name.")
