# Instructions

`docs/` contains high-level documentation about the app’s design choices and intended behavior. I’ll try to keep it up to date. If anything you need for the task is unclear or too vague, point out the specific gap and ask me to update the docs before proceeding with that part.

My priority is to keep the code minimal, readable, maintainable.

I am still learning Python and this is my first time using Qt/Pyside.

I read every line of code, and I don't want to be distracted by advanced language and Qt features that add little value to the project. Start with the bare minimum, and I can decide whether we need something more polished/production-grade.

I want to go step by step, with small changes I can read and understand before we move on. If you’re about to generate more than 500 lines of code at once, that’s usually a sign we should break the work into smaller steps. If my request is too vague or open-ended, push back and ask me to narrow it to one specific change.

## Style Preferences

* Don't add slop to README unless I explicitly ask for it.
* Don’t generate unit tests unless I explicitly ask for them. If I want tests for a particular feature, I’ll ask for them. Keep any tests I request focused on behavior that matters to the project, and skip contrived cases that add little value.
* Use blank lines to separate steps. If there are more than 10 lines of code without a blank line, look for a natural place to break up the block.
* Don’t pack too much logic into a single line. For example, if an if statement chains several conditions and I have to pause to work out what it checks, split it into separate if statements when that makes the flow easier to follow.