'''

#code for task 2

'''

from collections import defaultdict
total=0
artist_total=defaultdict(int)
with open("plays.txt" ,"r", encoding="utf-8") as file:
    for line_n0, line in enumerate(file, start=1):
        line=line.strip()
        parts=line.split(" | ")
        date, artist, track ,seconds = parts
        secs=int(seconds)
        total+=secs
        artist_total[artist]+=secs

mins=total//60
artist_min=[
(artist,secs//60)
for artist,secs in artist_total.items() ]

artist_min.sort(key=lambda item: (-item[1]) )

print ("\nTop 5 artists:")
for position, (artist,mins) in enumerate (artist_min[:5], start=1):
    print(f"{position}. {artist}: {mins} min")
 


    

