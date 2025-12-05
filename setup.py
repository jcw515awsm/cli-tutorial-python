from setuptools import setup

setup(
    name="my_cli_tool",
    version='0.1',
    py_modules=["main"],
    install_requires=[
        'click',
    ],
    entry_points='''
    [console_scripts]
    mycli=main:cli
''',
)