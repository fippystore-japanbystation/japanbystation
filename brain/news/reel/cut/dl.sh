while true; do python3 dub.py >> dub.log 2>&1; [ $? -eq 3 ] || break; done
