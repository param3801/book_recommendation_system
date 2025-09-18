from django.shortcuts import render
import pickle
import numpy as np

# Create your views here.
def home(req):
    pouplar_df = pickle.load(open('popular.pkl','rb'))
   

    # n = len(pouplar_df['Book-Title'].values)
    n = 10
    book_names=list(pouplar_df['Book-Title'].values)
    nums_rating=list(pouplar_df['nums_rating'].values)
    avg_rating=list(pouplar_df['avg_rating'].values)
    Book_Author=list(pouplar_df['Book-Author'].values)
    Book_images=list(pouplar_df['Image-URL-S'].values)
    books = zip(book_names,nums_rating,avg_rating,Book_Author,Book_images)
    context = {
        'books':books

    }
    return render(req, 'home.html',context)


def recommend(req):
    return render(req,'recommend.html')


def recommeded_books(req):
    books_df = pickle.load(open('books.pkl','rb'))
    pt= pickle.load(open('pt.pkl','rb'))
    similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))
    if req.method== 'POST':
        book_name = req.POST['search'].strip()
        if book_name not in pt.index:
            error =  f"❌ Book '{book_name}' not found. Please try another title."
            context={
                'error':error
            }
            return render(req, 'recommend.html', context)
        index = np.where(pt.index==book_name)[0][0]
        similar_items= sorted(list(enumerate(similarity_scores[index])),key=lambda x:x[1],reverse=True)[1:6]
        if book_name not in pt.index:
            context['message'] = f"❌ Book '{book_name}' not found. Please try another title."
            return render(req, 'recommend.html', context)
        data = []
        for i in similar_items:
            item = []
            temp_df = books_df[books_df['Book-Title']== pt.index[i[0]]]
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
            data.append(item)

        context={
            'data':data,
        }
        return render(req,'recommend.html',context)
    return render(req,'recommend.html')





    
