import click
import os
from jinja2 import Environment, FileSystemLoader

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")

@click.group()
def cli():
    pass

@cli.command()
@click.option("--name", prompt="项目名称")
@click.option("--type", type=click.Choice(["widgets", "qml"]), prompt="使用类型", default="widgets")
def init(name, type):
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    context = {
        "project_name": name,
        "type": type,
    }

    target_path = os.path.join(os.getcwd(), name)
    os.makedirs(target_path, exist_ok=True)

    for root, dirs, files in os.walk(TEMPLATE_DIR):
        rel_path = os.path.relpath(root, TEMPLATE_DIR)
        target_dir = os.path.join(target_path, rel_path)
        os.makedirs(target_dir, exist_ok=True)

        for file in files:
            if file.endswith(".j2"):
                template = env.get_template(os.path.join(rel_path, file) if rel_path != "." else file)
                content = template.render(context)

                out_file = os.path.join(target_dir, file[:-3])  # 去掉 .j2
                with open(out_file, "w", encoding="utf-8") as f:
                    f.write(content)

        click.echo(f"项目 {name} 创建成功！")
    # for file in ["CMakeLists.txt.j2", "main.cpp.j2"]:
    #     template = env.get_template(file)
    #     content = template.render(context)
    #     out_file = os.path.join(target_path, file.replace(".j2", ""))
    #     with open(out_file, "w", encoding="utf-8") as f:
    #         f.write(content)

    # click.echo(f"项目 {name} 创建成功！")

if __name__ == "__main__":
    cli()
