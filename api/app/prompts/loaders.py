from pathlib import Path    # this is important for coding agents class of path

PROMPTS_DIR=Path(__file__).parent #api/app/prompts   double underscore means what is your current path 

def get_prompt(name:str , version:str="v1") ->None:
    return(PROMPTS_DIR / name / f"{version}.md").read_text(encoding="utf-8").strip()

#name inside brackets means:agent_name/prompt_name?
#name:which is support/system
#version inside bracket means:v1
#path:api/app/prompts/support/system/v2