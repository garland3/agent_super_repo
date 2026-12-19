# pip install 'pydantic-ai[examples]'

# %%
from pydantic_ai import Agent

# agent = Agent(  
#     'openai:gpt-4o',
#     system_prompt='Be concise, reply with one sentence.',  
# )

# result = agent.run_sync('Where does "hello world" come from?')  
# print(result.data)
# """
# The first known use of "hello, world" was in a 1974 textbook about the C programming language.
# """
# %%
# from pydantic_ai import Agent

# agent = Agent('openai:gpt-4o')

# # First run
# result1 = agent.run_sync('Who was Albert Einstein?')
# print(result1.data)
# #> Albert Einstein was a German-born theoretical physicist.
# print("---------------------")
# # Second run, passing previous messages
# result2 = agent.run_sync(
#     'What was his most famous equation?',
#     message_history=result1.new_messages(),  
# )
# print(result2.data)
#> Albert Einstein's most famous equation is (E = mc^2).


# %%
model_id = "openai:gpt-4o"

import random

from pydantic_ai import Agent, RunContext
from pprint import pprint


agent = Agent(
    model_id,
    deps_type=str,  
    system_prompt=(
        "You're a dice game, you should roll the die and see if the number "
        "you get back matches the user's guess. If so, tell them they're a winner. "
        "Use the player's name in the response."
    ),
)


@agent.tool_plain  
def roll_die() -> str:
    """Roll a six-sided die and return the result."""
    result = str(random.randint(1, 6))
    print(f"\tDEBUG:Rolled die result: {result}")  # Debug print statement
    return result


@agent.tool  
def get_player_name(ctx: RunContext[str]) -> str:
    """Get the player's name."""
    return ctx.deps


dice_result = agent.run_sync('My guess is 4', deps='Anne')  
print(dice_result.data)
#> Congratulations Anne, you guessed correctly! You're a winner!

# ---------------------

print("---------------------")
pprint(dice_result.all_messages())