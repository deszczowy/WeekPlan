# Command-Line Interface

[Back to README](../README.md)

Basic script call only requires the path to the activity file.

```bash
python weekplan.py <input_file>

weekplan <input_file>
```

The script will then create a printout using the default settings. There are commands available to extend the capabilities of standard processing as well as several helpful switches.

From now on, I will use standalone application calls in documentation examples.

### Help
```
--help
-h
```
Display help information and exit. Although I try to keep the documentation always up to date, you can get a most current description of available commands via this switch.

### Script version
```
--version
-v
```
Display the application version and exit.

### Output file name

```
--output
-o
```
By default script will take the input file name and use it to name a `png` file with schedule print. With this option You can specify the output file name - just a name, script will add proper extension.

Below example will produce `schedule-print.png` file, instead of default `my-plan.png`.

```bash
weekplan my-plan.txt --output schedule-print
```

### Background picture for schedule

```
--background
-b
```
By default, the weekly plan is printed on a white canvas, but you can use this option to provide the script with a graphic file that will be inserted as a background for the activity chart. If the file is not a valid picture, the script will print appropriate information, but will proceed with the default settings.

### Logging destination file

```
--logfile
-l
```
Main output channel is command line, but you may want to save output on disk. Use this command to point to the log file. If the file does not exist, the script will create it. If the file exists, script output will be added to it (the existing content will not be ereased).

### Script verbosity

```
--talk
-t
```
This parameter controls script verbosity level. Possible values are:

|Value|Description|
|---|---|
|`none`|Script will run completly silent|
|`normal`|Greeting, processing stages confirmations, file validation notices|
|`debug`|Normal level notices plus additional processing messages usefull mainly for error analyze|
|`info`| Debug level notices plus every other additional messages left in script, human readable or not|

Default is `normal`.

### Persons schedules sorting order

```
--sort
-s
```
Detemines the sorting order for persons from the activity file. Sorting is done by person's name and affects the order in which people appear on the printout - in the daily activity diagram and in the schedule description.

|Value|Description|
|---|---|
|`original`|Persons are added to the printout as they appears in activity file|
|`az`|Persons will be sorted in ascending order|
|`za`|Persons will be sorted in descending order|

Default is `original`.

### Range of days

```
--range
-r
```
By default, script prints all days of the week, even if no person has activities on them. You can change the range of days included into schedule print by using this command. Limiting the number of printed days can help make schedule more readable by increasing the width of the day columns.

|Value|Description|
|---|---|
|`workdays`|Only days from monday to friday|
|`weekend`|Skips working days|
|`scope`|Prints only days from the first to the last day with activities|
|`active`|Skips days without activities|
|`all`|Print all days, no matter what|

Default is `all`.

### Title position

```
--position
-p
```
The schedule title is printed just below the weekly activity chart. You can decide where to place it or to hide it completely.


|Value|Description|
|---|---|
|`left`|Title will be left aligned|
|`right`|Title will be right aligned|
|`hidden`|Don't print schedule title at all|

Default is `left`.

### Wrapping options

```
--wrap
-w
```
Labels for activities on the plan should be as short and descriptive as possible. However, sometimes it is not possible to give a short name. With this option you can define what the program should do when it encounters text that exceeds the available width of the day column.

|Value|Description|
|---|---|
|`cut`|Label will be cut to fit column|
|`short`|Label will be shortened, and the fact of shortening will be indicated by adding an ellipsis at the end|
|`multiline`|Label will be wrapped into multiline text|

Default is `short`.

Default is `left`.
