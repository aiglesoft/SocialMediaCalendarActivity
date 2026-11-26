Social Media Activity Calendar Analyzer

Step-by-step Python project

Plan

Six small files, each tested before moving to the next. Only step 5 needs an external library (matplotlib). 
The project was designed from scratch with the simplest possible structure. 
To make it your own, change the fields or platforms in step 1.
What each step does

Step 1, step1_generate_data.py: create the data.

An analyzer needs data. This file generates activity.csv with 60 days of fictitious posts: date, hour,
platform, likes, comments, shares. The values are random but fixed by seed(1), so you always get the same file.
A small likes bonus is added for posts at 18h and 20h so the analysis finds a real pattern to detect.

Step 2, step2_load_data.py: load the data.

It reads the CSV and turns each row into a Python dictionary, converting text into real types 
(the date becomes a date object, hour and likes become integers). 
It also computes each post's engagement: likes + comments + shares. The load_data() function is reused by all later steps.

Step 3, step3_analysis.py: analyze the activity.

This is the core. One function, group_average, groups posts by a criterion (weekday, hour or platform) 
and computes, for each group, the number of posts and the average engagement. 
The same mechanism serves all three analyses, so no code is repeated. 
The program then prints the best day, hour and platform.

Step 4, step4_calendar_view.py: the activity calendar.

This is the “calendar” part of the theme. Using the standard calendar module, it draws a month in text. 
Each cell shows the day number and the number of posts that day, for example 15:2, or 15:- when there are none. 
It also reports how many days had no posts.

Step 5, step5_charts.py: the charts.

It reuses the step 3 functions (no calculation is repeated) 
and draws two bar charts side by side: average engagement by weekday and by hour. 
The best result in each chart is highlighted. The image is saved as chart.png.

Step 6, main.py: the main program.

It ties all steps together in a menu and contains no analysis logic of its own. 
If activity.csv does not exist, it tells you to run step 1 first. 
It is the only file you need to launch to present the project.

How to run

Put the files in one folder, then:
python step1_generate_data.py    # once, creates activity.csv
python main.py                   # menu: analysis, calendar, chart

Each file can also be run on its own, to present the project step by step. 
Only step5_charts.py needs an installation: pip install matplotlib.
