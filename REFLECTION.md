## Reflection

1)  What was the hardest part for you, and how did you work through it?

  The hardest part was learning and understanding a new programing language (python) which i have never used before, Understanding how python converts JSON to its own langauge and setting up the python environment to test my script was a tough one.

2)  What would you do if your script reported a real client site as UNHEALTHY at 3 AM?

Firstly i will check the system logs to verify where the issue is coming from, Once i identify the issue and its something i can handle on my own, i will immediately begin working on the issue to get it resolved and get the client site up and running  but if its beyond what i can do, then i will file an incident report and escalate the issue to the relevant team.

3) If we scaled this to 1,000 URLs, what would you change?

I will improve performance by introducing concurrency instaed of checking the websites 1 after the other, i will us asynchronous requests so multiple websites can be checked at once and insted of printing output to the terminal, i will redirect all output to a file or database so results can properly be review. 

## Note that this project was done with the assistance of chatGPT, however i didnt just do a copy and paste, firstly i went through the assignment to understand the subject matter and what was needed from me, then i stated working on project and included ChatGPT when i had to create my program's code since i decide to use Python which is new to me.
From my understanding and what i gathered , using python to monitor systems and report status is more efficient than using bash which will make your script verbose.
I completely reviewed and clearly understood every code that was given to me by Chatgpt and i tested codes and noticed errorrs which were corrected before proceding.

What i also understand about using  python to monitor sites is that it  can't open websites or send HTTP requests normally, you will have to get e dependency (requests) which will allow your program open websites and send HTTP requests and get responses.


