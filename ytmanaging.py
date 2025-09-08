import sqlite3
con=sqlite3.connect('YT_videos_db')
cursor=con.cursor()

cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        time TEXT NOT NULL
    )
               ''')

def display_video_list():
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)
               
def add_video(Vname,Vlength):
    cursor.execute("INSERT INTO videos (name,time) VALUES (?,?)",(Vname,Vlength))    
    con.commit()

def update_video(id,Vname,Vlength):
    cursor.execute("UPDATE videos SET name=?,time=? WHERE id=?",(Vname,Vlength,id))
    con.commit()
    
def delete_video(id):
    cursor.execute("DELETE FROM videos WHERE id=?",(id,))
    con.commit()
    
def main():
    
    while True:
        print("\nYouTube Manager | Enter your choice :")
        print("1.Display full list")
        print("2.Add video")
        print("3.Remove video")
        print("4.Update video")
        print("5.Exit from App")
        choice=input("Enter your choice: ")
        
        if choice=='1':
            display_video_list()
        elif choice=='2':
            Vname=input("Enter video name: ")
            Vlength=input("Enter video length: ")
            add_video(Vname,Vlength)
        elif choice=='3':
            id=int(input("Enter video id: "))
            Vname=input("Enter video name: ")
            Vlength=input("Enter video length: ")
            update_video(id,Vname,Vlength)
        elif choice=='4':
            id=int(input("Enter video id: "))
            delete_video(id)
        elif choice=='5':
            break
        else:
            print("Invalid input")
    con.close()
       
if __name__=="__main__":
    main()