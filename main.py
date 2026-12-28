import os

TEXT = """To Rosa, who runs a laundromat with 14 machines. From Dryer Four, $12 for this month, cancel by texting stop.
Message: Rosa, I'm an AI, not a rep who'll drop by. Dryer 4's been dead nine days, so your other dryers are doing the arguing for you. Let me text regulars when one frees up this Saturday. You check the list first, I send nothing you didn't approve, and if the line by the dryers isn't shorter, don't pay. Try just Saturday?
Rosa, 69 out of 100 so far: You say cancel by texting stop, and I was burned that way for eight months. Show me how I stop before I pay a cent.
I answered: Fair. Before Saturday, I'll text you from the same number and you reply stop. You'll see it end, no charge, no form, no call. If that test doesn't work, we're done and dryer 4 stays the only thing here that quit on you.
Rosa, 82 out of 100, sold: Fine. Text me the stop test before Saturday, then I'll let you know. Dryer 4 can stay dead, but I want to see that cancel work first."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(TEXT)
