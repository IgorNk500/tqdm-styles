# setup.py
# Template formatter for additional TQDM modules
import os
from sys import stderr
from string import Template

from setuptools import setup, find_packages, Command
from setuptools.command.build_py import build_py as _build_py

MODULES = [
    {   # tqdm.notebook
        "name":   "IPython",
        "module": "notebook"
    },

    {
        # tqdm.auto
        "name":   "Default/IPython (auto)",
        "module": "auto"
    },

    {
        # tqdm.autonotebook
        "name":   "IPython (warning if not found)",
        "module": "autonotebook"
    },

    {
        # tqdm.asyncio
        "name":   "Async",
        "module": "asyncio"
    },

    {
        # tqdm.gui
        "name":   "Matplotlib GUI",
        "module": "gui"
    },

    {
        # tqdm.tk
        "name":   "Tkinter GUI",
        "module": "tk"
    },

    {
        # tqdm.rich
        "name":   "Rich",
        "module": "rich"
    }
]

PACKAGES     = find_packages()
ROOT_PACKAGE = PACKAGES[0]

TEMPLATES_DIR = os.getenv("TQDM_STYLES_TEMPLATES_DIR", "template")
TEMPLATE_PY   = os.path.join(TEMPLATES_DIR, os.getenv("TQDM_STYLES_TEMPLATE_PY" ,"template.py"))
TEMPLATE_PYI  = os.path.join(TEMPLATES_DIR, os.getenv("TQDM_STYLES_TEMPLATE_PYI" ,"template.pyi"))

class BuildTemplates(Command):
    description = f"Build templates from {TEMPLATES_DIR} dir"

    user_options = [
        ("encoding=", "e", "Template files encoding")
    ]

    def __init__(self, dist, **kwargs):
        super().__init__(dist, **kwargs)
        self.encoding: str | None = None

    def initialize_options(self):
        self.encoding = None

    def finalize_options(self):
        if self.encoding is None:
            self.encoding = "utf-8"

    def run(self):
        for module in MODULES:
            print(f"build_templates: building for tqdm.{module['module']}", file=stderr)
            target_py  = os.path.join(ROOT_PACKAGE, module["module"] + ".py")
            target_pyi = os.path.join(ROOT_PACKAGE, module["module"] + ".pyi")

            print("build_templates: processing .py")
            with open(TEMPLATE_PY, "r", encoding=self.encoding) as f:
                data_py = Template(f.read()).safe_substitute(
                    tqdm_name=module["name"],
                    tqdm_module=module["module"],
                    pyi=module["module"] + ".pyi"
                )

            print("build_templates: processing .pyi")
            with open(TEMPLATE_PYI, "r", encoding=self.encoding) as f:
                data_pyi = Template(f.read()).safe_substitute(
                    tqdm_name=module["name"],
                    tqdm_module=module["module"],
                    pyi=target_pyi
                )

            print("build_templates: saving .py to", target_py)
            with open(target_py, "w", encoding=self.encoding) as f:
                f.write(data_py)

            print("build_templates: saving .pyi to", target_pyi)
            with open(target_pyi, "w", encoding=self.encoding) as f:
                f.write(data_pyi)

        print("build_templates: completed", file=stderr)

class ClearTemplates(Command):
    description = f"Clear all templates from {TEMPLATES_DIR} dir"
    user_options = []

    def initialize_options(self):
        pass

    def finalize_options(self):
        pass

    def run(self):
        for module in MODULES:
            print(f"clear_templates: removing for tqdm.{module['module']}", file=stderr)
            target_py  = os.path.join(ROOT_PACKAGE, module["module"] + ".py")
            target_pyi = os.path.join(ROOT_PACKAGE, module["module"] + ".pyi")

            if os.path.isfile(target_py):
                os.remove(target_py)
                print(f"clear_templates: removed {target_py}", file=stderr)

            if os.path.isfile(target_pyi):
                os.remove(target_pyi)
                print(f"clear_templates: removed {target_pyi}", file=stderr)

        print("clear_templates: completed", file=stderr)

class BuildPy(_build_py):
    def run(self):
        self.run_command("clear_templates")
        self.run_command("build_templates")
        super().run()

setup(
    packages=PACKAGES,
    cmdclass={
        "build_templates": BuildTemplates,
        "clear_templates": ClearTemplates,

        "build_py": BuildPy
    }
)
