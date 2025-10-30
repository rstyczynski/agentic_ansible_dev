## Agentic Hello World

This is a minimal demo that showcases an "agent" performing a tiny plan:

- Greet the user using an `echo` tool
- Compute `2 + 2` using a `calculator` tool
- Print a final answer

### Run

```bash
python3 agent_demo/agent.py
```

No dependencies are required beyond Python 3.9+.

### How it works (brief)

- **Agent loop**: The demo prints a goal, emits thoughts, calls tools, and produces a final answer.
- **Tools**: Registered functions the agent can invoke, like `calculator` and `echo`.
- **Safety**: The calculator accepts only simple arithmetic characters and evaluates in a restricted environment.

### Customize

- Add a new tool in `agent_demo/agent.py` by creating a new `Tool` and registering it in `main()`.
- Change the goal and steps in `MiniAgent.run_demo()` to see different behavior.


