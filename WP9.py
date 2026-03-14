"""
Unit 9: Describe refactoring and its benefits.
Refactoring in coding is essentially organizing. 
It is when the external part of the program stays untouched, but the internal part changes. 
The code has been changed to be more organized, cleaner, and more efficient. 
One of the biggest advantages of refactoring is improved readability. 
Oftentimes, the code can be messy and hard to read and understand, so refactoring does the job of simplifying the logic, renaming variables to make them clearer (bottle vs. number_bottles), 
and organizing the code to make it much easier for others to read the code. It also helps with easier maintenance. 
Many times, programs need updates or simply need to add new features. 
If the code is messy, then not only does it becomes harder to find the issues, but also becomes difficult to implement the changes. 
For example, if there were a heavily nested loop (shown below) and if there was a logic error in this code, then fixing the code would be much more difficult. 

if score > 50:
	if passed_final: 
		if attendance > 80:
			if no_disciplinary_actions:
				if other_graduation_requirements_complete:
					print(“The student qualifies for graduation”)
"""