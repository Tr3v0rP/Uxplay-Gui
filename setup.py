
from setuptools import setup

setup(
    name="UxPlayGUI",
    version="0.1.0",
    description="A simple GUI for the aircast server UxPlay",
    author="Gemini",
    py_modules=["uxplay_gui"],
    entry_points={
        'gui_scripts': [
            'uxplay-gui = uxplay_gui:main'
        ]
    },
)
