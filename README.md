# MIT-2027-solutions
// the way my codes work

Task one:
First, the program reads the information from each line in the file plays.txt and it splits it into four categories so it can process the data
Then it calculates the total number of seconds, listened in a week and the listening time for each artist.
Next it converts it into minutes rounding down, and after that, it sort the artists based on their listening time making the first artist on the list the one with the most listening time. the numbers are turned negative, so the most listened will be the first since Python shorts numbers from smallest to largest by default.
Lastly, it prints the total number of minutes listened to music that week and the most played artist of the week with their total listening minutes.

Task two:
It works the exact same way, but at the end instead of printing the total listening time of the week and only the top artist ,it displays the top five artist and their total listening time.

Task three:
This program reads a listening history of a year from json file and calculates the music statistics for that year.
It uses a function named summary that receives three arguments : the list of listening records from the json file, the year of the records and the number of top artists and tracks that should appear in the final result.
In the function called summarry, it calculates the total listening time of the year and creates dictionaries to start the listening time for each artist, the number of plays for each truck and the total listening time for each month
Firstly it initializes all 12 months that format each number using two digits.This ensures that even months without any listening tracks will appear in the final results. Then it makes sure that podcast and plays shorter than 30 seconds are ignored in the results. If the artist or track name is missing, the record is also ignored. After that, it converts the timestamp into coordinated universal time, and then in a way that python can read it. Next it extract the month from the timestamp as a two digit string and it adds the listening duration of the track to the statistics for that month. In the meantime, it makes sure that using both the track name and the artist, songs with the same name will not be mixed up.
In order to sort the records from the highest listening time to the lowest it turns the total time of each artist to negative. This way the artist with the highest time becomes the one with the smallest number bringing him to the top since python sorts numbers from smallest to largest by default. Then it keeps only the requested number of artists (--top) with default 5.The program then creates a list with the remaning artist and the listening minutes. In order to find the top tracks, it sorts the individual tracks by the number of times that they were played. Lastly, it combines all the calculated information into one dictionary and convert the monthly listening time from milliseconds to minutes. The function summary ends here.
In the main function, it customizes the program and checks that the top required artists when given is not a negative number. Otherwise it prints an error message stopping the program. Once all the information that are given are correct, it calls the function summary.
The resulting dictionary is then converted into json format. If the user has specified output file using --out the results are saved in that file otherwise they are printed directly to the screen

Sent from my iPhone
