## Reflection

1)  What was the hardest part for you, and how did you work through it?

  The hardest part was learning and understanding a new programing language (python) which i have never used before, Understanding how python converts JSON to its own langauge and setting up the python environment to test my script was a tough one.

2)  What would you do if your script reported a real client site as UNHEALTHY at 3 AM?

Firstly i will check the system logs to verify where the issue is coming from, Once i identify the issue and its something i can handle on my own, i will immediately begin working on the issue to get it resolved and get the client site up and running  but if its beyond what i can do, then i will file an incident report and escalate the issue to the relevant team.

3) If we scaled this to 1,000 URLs, what would you change?

I will improve performance by introducing concurrency instaed of checking the websites 1 after the other, i will us asynchronous requests so multiple websites can be checked at once and insted of printing output to the terminal, i will redirect all output to a file or database so results can properly be review. 

