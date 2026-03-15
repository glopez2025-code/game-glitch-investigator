# Reflection: Game Glitch Investigator

## 1. What was broken when you started?

When I first ran the game, it would accept guesses but it did not show the higher or lower hints. If I guessed a number that was too high or too low, nothing happened. The only feedback that worked was when the correct number was guessed. That meant the logic for checking guesses was not being used properly after submitting a guess.

## 2. How did you use AI as a teammate?

I used GitHub Copilot to help review the code and locate where the guess was being handled in app.py. With Copilot’s suggestions, I looked at the section where guesses were submitted and noticed that the function that checks the guess was not being called. After adding the correct function call, the hints started working.

## 3. Debugging and testing your fixes

After fixing the logic, I ran the game again to test it manually. I made guesses that were higher and lower than the secret number to confirm the correct hints appeared. I also created pytest tests in test_game_logic.py to verify that the check_guess() function returns "Too High", "Too Low", and "Win" for different inputs. Running pytest showed that all tests passed.

## 4. What did you learn from this process?

This assignment showed me how important it is to separate the logic from the user interface. Moving the logic into logic_utils.py made the code easier to test. It also showed me that even if a program runs, parts of the logic might not actually be connected correctly.

## 5. Looking ahead: your developer habits

One habit I want to keep using is writing simple tests after fixing a bug. The tests helped confirm that the logic worked the way it should. I also learned that AI tools can help find issues faster, but it is still important to run the code and verify the results myself.