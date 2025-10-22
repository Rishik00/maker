import os
import subprocess
import platform
import typer
import sys
from rich import print
from rich.progress import track

PLATFORM = platform.system()
app = typer.Typer()

def print_base_instructions(projectname):
    print(f"\n[bold green] Yayy! Project '{projectname}' has been created[/bold green]")
    print("\n[bold cyan]Alright dummy, do this:[/bold cyan]")
    print("  1. [yellow]cd[/yellow] into your project folder")
    print("  2. Run [magenta]uv init[/magenta] to set up your virtual environment")
    print("  3. Add dependencies via [magenta]uv add <package>[/magenta]")

    print("\n[green] You’re all set. (Finish the project, or else-) ![/green]\n")
    print("if you don't know what the above things meant, rethink your life :)")


## TODO: figure out why is this bitch not working
def init_env(project_dir: str):

    if os.getcwd() != project_dir:
        os.chdir(project_dir)

    # Initialize uv
    subprocess.run(['uv', 'init'], check=True)

    print("Your stupid env is init!")


def create_python_project(projectname: str):
    base_path = os.getcwd()
    if os.path.exists(os.path.join(base_path, projectname)):
        print(f"[red] Project '{projectname}' already exists![/red]")
        return

    print(f"\n[bold blue] Creating new Python project:[/bold blue] [yellow]{projectname}[/yellow]")
    os.mkdir(f'{base_path}/{projectname}/')
    
    project_path = f'{base_path}/{projectname}/'
    current_dir = f'{base_path}/{projectname}/src'
    print("[cyan] Making /src and /docs folders...[/cyan]")
    
    for folder in track(['src', 'docs', 'tests'], description="Creating folders..."):
        os.makedirs(os.path.join(base_path, projectname, folder), exist_ok=True)

    print("[cyan] Made src/ and docs/, moving to add files in each of them...[/cyan]")
    os.chdir(f'{project_path}/src/')

    for file in ['main.py', 'utils.py']:
        open(f"{current_dir}/{file}", "w").close()
    
    current_dir = f'{base_path}/{projectname}/docs'
    open(f"{current_dir}/{projectname}.md", "w").close()

    print_base_instructions(projectname)

    return current_dir, project_path

def create_research_project(projectname: str):
    print(f"\n[bold blue]🧪 Creating new Research project:[/bold blue] [yellow]{projectname}[/yellow]")
    base_path = os.getcwd()
    if os.path.exists(os.path.join(base_path, projectname)):
        print(f"[red] Project '{projectname}' already exists![/red]")
        return
    
    print(f"[cyan] Making /src and /docs folders...[/cyan]")
    os.mkdir(f'{base_path}/{projectname}/')
    
    project_path = f'{base_path}/{projectname}/'
    current_dir = f'{base_path}/{projectname}/src'

    ## TODO: Make the gitignore file

    for folder in track(['src', 'docs', 'tests', 'experiments'], description="Creating folders..."):
        os.makedirs(os.path.join(base_path, projectname, folder), exist_ok=True)

    print("[cyan] Made src/ and docs/, moving to add files in each of them...[/cyan]")
    os.chdir(f'{project_path}/src/')

    open(f"{current_dir}/main.py", "w").close()
    open(f"{current_dir}/utils.py", "w").close()
    
    current_dir = f'{base_path}/{projectname}/docs'
    open(f"{current_dir}/{projectname}.md", "w").close()

    current_dir = f'{base_path}/{projectname}/tests'
    open(f"{current_dir}/test.py", "w").close()

    current_dir = f'{base_path}/{projectname}/experiments'    
    open(f"{current_dir}/experiment_1.py", "w").close()
    print_base_instructions(projectname)

    return current_dir, project_path

@app.command()
def main(projectname: str, type: str):
    if not projectname:
        return ValueError("[red] projectname not given, please specify a project name.[/red]")
    
    if not type or type not in ['research', 'python-project']:
        return ValueError("[red] Invalid type. Use 'research' or 'python-project'.[/red]")        

    if type == "res":
        create_research_project(projectname)
    elif type == "basic":
        create_python_project(projectname)

    # print("Lets get your stupid libraries installed")
    # init_env(project_path)

if __name__ == "__main__":
    app()
