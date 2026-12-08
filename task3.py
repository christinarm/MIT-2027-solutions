'''
task 3 

'''
import json
import argparse
from collections import defaultdict
from datetime import datetime

def summary (history, year, top):
    total=0
    artist_ms=defaultdict(int)
    tracks=defaultdict(int)
    month=defaultdict(int)
    
    for eachmonth in range(1,13):
        month[f"{eachmonth:02d}"]=0
    
    for song in history:
        if song.get ("episode_name"):
            continue
        ms=song.get("ms_played" ,0)
        if ms<30000:
            continue
        
        date=datetime.fromisoformat (song["ts"].replace("Z", "+00:00"))
        track=song.get("master_metadata_track_name")
        artist=song.get("master_metadata_album_artist_name")
        
        if not track or not artist:
            continue
        
        eachmonth=date.strftime("%m")
        total+=ms
        artist_ms[artist]+=ms
        month[eachmonth]+=ms
        tracks[(track,artist)]+=1
        
    top_artist= sorted(artist_ms.items(), key=lambda items:(-item[1])) [:top]
    fav_artist= []
    
    for artist,millisecs in top_artist:
        fav_artist.append({
            "name": artist,
            "minutes": millisecs//60000 })
            
    top_track= sorted(tracks.items(), key=lambda items:(-item[1])) [:top]
    fav_track=[]
    for (track,artist),song in top_track:
        fav_track.append({
            "name": track,
            "artist": artist,
            "plays": song
            })
    result= {
        "year": year,
        "minutes": total//60000,
        "top_artists": fav_artist,
        "top_tracks": fav_track,
        "minutes_by_month": { eachmonth: millisecs//60000
        for eachmonth,millisecs in month.items()
        } 
    } 
    return result
    
    
def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("history")
    parser.add_argument("--year", type=int, required=True)
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--out")

    args= parser.parse_args()

    if args.top < 1:
        parser.error("--top must be at least 1")

    with open(args.history, "r", encoding="utf-8") as file:
        history= json.load(file)

    final= summary(
        history,
        args.year,
        args.top
    )

    output= json.dumps(
        final,
        indent=2,
        ensure_ascii=False
    )

    if args.out:
        with open(args.out, "w", encoding="utf-8") as file:
            file.write(output + "\n")
    else:
        print(output)


if __name__ == "__main__":
    main()

