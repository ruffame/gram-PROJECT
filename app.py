from flask import *
import pymysql

app= Flask(__name__)

# define endpoint 
@app.route("/api/reviews", methods=["POST"])
# reviews function 


def reviews ():
    # user inputs
    comments = request.form["comments"]
    rating = request.form["rating"]
    created_at=request.form["created_at"]
    
    # connection to databaase
    connection = pymysql.connect(
          host="localhost", 
          user="root",
          password="",
          database="gram database")
    # define the cursor 
    cursor=connection.cursor()
    id=cursor.lastrowid

    # sql to insert comment and rating 
    sql= "insert into reviews(rating,comments,created_at)values(%s,%s,%s) "
    data=(rating,comments,created_at)
    # cursor execute 
    cursor.execute(sql,data)
    # save changes 
    connection.commit()
    return jsonify({
    "comments": comments,
    "created_at": created_at,
    "rating":rating})


# define the route for favourites 
@app.route("/api/getreviews",methods=["GET"])
# GET reviews function
def get_reviews ():
    # connection to database 
    connection = pymysql.connect(
        host="localhost", 
        user="root",
        password="" ,
        database="gram database"  )
     #  step4 : define the cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
     # define sql to get the reviews   
    sql="select comments,rating from reviews "
    # execute/run wuery
    cursor.execute(sql)
    # fetch ll reviews 
    all_reviews= cursor.fetchall()
    return jsonify(all_reviews)


# define endpoint for favourites
@app.route("/api/favourites")


app.run(debug=True)