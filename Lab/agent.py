import json
import psutil
import torch

from transformers import AutoTokenizer, AutoModelForCausalLM


# ============================================================
# TOOL 1
# ============================================================

def check_cpu() -> str:
    """
    Check current CPU utilization.

    Returns:
        Current CPU utilization percentage.
    """

    cpu = psutil.cpu_percent(interval=1)

    return f"CPU utilization is {cpu}%."


# ============================================================
# TOOL 2
# ============================================================

def check_memory() -> str:
    """
    Check current memory utilization.

    Returns:
        Current memory utilization and available memory.
    """

    memory = psutil.virtual_memory()

    return (
        f"Memory utilization is {memory.percent}%. "
        f"Available memory is "
        f"{memory.available / (1024 ** 3):.2f} GB."
    )


# ============================================================
# TOOL 3
# ============================================================

def check_disk() -> str:
    """
    Check C drive disk utilization.

    Returns:
        Current disk utilization and free space.
    """

    disk = psutil.disk_usage("C:\\")

    return (
        f"C drive utilization is {disk.percent}%. "
        f"Free space is "
        f"{disk.free / (1024 ** 3):.2f} GB."
    )


# ============================================================
# TOOL 4
# ============================================================

def check_processes() -> str:
    """
    Find processes consuming the most CPU.

    Returns:
        Top CPU-consuming processes.
    """

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "cpu_percent"]
    ):
        try:
            processes.append(
                (
                    process.info["cpu_percent"],
                    process.info["pid"],
                    process.info["name"]
                )
            )

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied
        ):
            pass

    processes.sort(reverse=True)

    result = []

    for cpu, pid, name in processes[:5]:

        result.append(
            f"PID={pid}, "
            f"Process={name}, "
            f"CPU={cpu}%"
        )

    return "\n".join(result)


# ============================================================
# TOOL REGISTRY
# ============================================================

tools = [
    check_cpu,
    check_memory,
    check_disk,
    check_processes
]


tool_map = {
    "check_cpu": check_cpu,
    "check_memory": check_memory,
    "check_disk": check_disk,
    "check_processes": check_processes
}


# ============================================================
# LOAD HUGGING FACE MODEL
# ============================================================

MODEL_NAME = "NousResearch/Hermes-2-Pro-Llama-3-8B"

print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto",
    device_map="auto"
)

print("Model loaded.")


# ============================================================
# AGENT FUNCTION
# ============================================================

def run_agent(user_request):

    messages = [

        {
            "role": "system",
            "content": """
You are a Windows DevOps troubleshooting agent.

You have access to tools that can inspect the local machine.

Use the tools when they are useful.

If the user asks you to investigate a problem,
collect the required information using the tools.

Do not invent system information.

After receiving tool results, provide a concise
DevOps-oriented diagnosis.
"""
        },

        {
            "role": "user",
            "content": user_request
        }

    ]


    # ========================================================
    # AGENT LOOP
    # ========================================================

    while True:

        inputs = tokenizer.apply_chat_template(
            messages,
            tools=tools,
            add_generation_prompt=True,
            return_dict=True,
            return_tensors="pt"
        ).to(model.device)


        outputs = model.generate(
            **inputs,
            max_new_tokens=256
        )


        generated_tokens = outputs[
            0
        ][
            inputs["input_ids"].shape[-1]:
        ]


        response = tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True
        )


        print("\nMODEL RESPONSE:")
        print(response)


        # ====================================================
        # CHECK WHETHER MODEL REQUESTED A TOOL
        # ====================================================

        if "<tool_call>" not in response:

            return response


        # ====================================================
        # EXTRACT TOOL CALL
        # ====================================================

        tool_text = response.split(
            "<tool_call>"
        )[1].split(
            "</tool_call>"
        )[0].strip()


        tool_call = json.loads(tool_text)


        tool_name = tool_call["name"]

        arguments = tool_call.get(
            "arguments",
            {}
        )


        print(
            f"\nAGENT DECIDED TO USE TOOL: "
            f"{tool_name}"
        )


        # ====================================================
        # FIND PYTHON FUNCTION
        # ====================================================

        if tool_name not in tool_map:

            return (
                f"Unknown tool requested: "
                f"{tool_name}"
            )


        function = tool_map[tool_name]


        # ====================================================
        # EXECUTE PYTHON TOOL
        # ====================================================

        result = function(
            **arguments
        )


        print("\nTOOL RESULT:")
        print(result)


        # ====================================================
        # SEND RESULT BACK TO MODEL
        # ====================================================

        messages.append(
            {
                "role": "assistant",
                "tool_calls": [
                    {
                        "type": "function",
                        "function": tool_call
                    }
                ]
            }
        )


        messages.append(
            {
                "role": "tool",
                "content": str(result)
            }
        )


# ============================================================
# MAIN PROGRAM
# ============================================================

print("\n======================================")
print("      Windows DevOps AI Agent")
print("======================================")

print("\nExample requests:")

print(
    "• Check my CPU and memory usage."
)

print(
    "• My machine is slow. Investigate."
)

print(
    "• Check disk usage."
)

print(
    "• Find processes consuming high CPU."
)

print(
    "\nType 'exit' to stop.\n"
)


while True:

    user_request = input(
        "DevOps Engineer: "
    )

    if user_request.lower() == "exit":

        print("Agent stopped.")

        break


    answer = run_agent(
        user_request
    )


    print("\nFINAL ANSWER:")
    print(answer)

    print("\n" + "-" * 60)