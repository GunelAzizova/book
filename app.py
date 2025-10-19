import streamlit as st
import pickle
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="Book Recommendation System",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Beautiful Custom CSS
st.markdown("""
    <style>
    /* Main background gradient */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    /* Animated header */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main-header {
        animation: fadeInDown 1s ease-out;
        text-align: center;
        color: white;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        font-size: 3em;
        margin-bottom: 1rem;
    }
    
    /* Card styling with hover effect */
    .book-card {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .book-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.3);
    }
    
    /* Image hover effect */
    img {
        border-radius: 10px;
        transition: transform 0.3s ease;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    img:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 16px rgba(0,0,0,0.3);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-size: 1.1em;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.3);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Star rating styling */
    .rating {
        color: #ffd700;
        font-size: 1.2em;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        text-align: center;
        font-size: 1.5em;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Sparkle animation */
    @keyframes sparkle {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .sparkle {
        animation: sparkle 2s infinite;
    }
    
    /* Divider styling */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, #764ba2, transparent);
        margin: 2rem 0;
    }
    
    /* Select box styling */
    .stSelectbox > div > div {
        background-color: white;
        border-radius: 10px;
    }
    
    /* Success message styling */
    .stSuccess {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        padding: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Load the pickle files with loading animation
@st.cache_resource
def load_data():
    try:
        popular_books = pickle.load(open('PopularBookRecommendation.pkl', 'rb'))
        pt = pickle.load(open('pt.pkl', 'rb'))
        books = pickle.load(open('book.pkl', 'rb'))
        similarity_scores = pickle.load(open('similarity_scores.pkl', 'rb'))
        return popular_books, pt, books, similarity_scores
    except FileNotFoundError as e:
        st.error(f"❌ Error loading data files: {e}")
        st.info("📁 Please make sure all pickle files are in the same directory as app.py")
        return None, None, None, None

# Recommendation function
def recommend_books(book_name, pt, books, similarity_scores):
    try:
        index = np.where(np.array(list(pt.index)) == book_name)[0][0]
        similar_items = sorted(
            list(enumerate(similarity_scores[index])),
            reverse=True,
            key=lambda x: x[1]
        )[1:9]
        
        recommendations = []
        for i in similar_items:
            item = []
            temp_df = books[books['Book-Title'] == pt.index[i[0]]]
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
            recommendations.append(item)
        
        return recommendations
    except IndexError:
        return None

# Main app
def main():
    # Animated title with emojis
    st.markdown('<h1 class="main-header">✨ 📚 Book Recommendation System 📚 ✨</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: white; font-size: 1.2em; text-shadow: 1px 1px 2px rgba(0,0,0,0.3);">Discover your next favorite book with AI-powered recommendations!</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Load data with spinner
    with st.spinner('🔮 Loading magical book data...'):
        popular_books, pt, books, similarity_scores = load_data()
    
    if popular_books is None:
        return
    
    # Sidebar with beautiful styling
    st.sidebar.markdown('<h2 style="color: white; text-align: center;">🎯 Navigation</h2>', unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "📍 Choose a page:",
        ["🔥 Popular Books", "🎯 Get Recommendations"],
        label_visibility="collapsed"
    )
    
    if page == "🔥 Popular Books":
        st.markdown('<div class="section-header">🔥 Top 100 Most Popular Books 🔥</div>', unsafe_allow_html=True)
        
        # Add some statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
                <div style='background: white; padding: 1.5rem; border-radius: 10px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
                    <h2 style='color: #667eea; margin: 0;'>📚</h2>
                    <h3 style='color: #333; margin: 0.5rem 0;'>100</h3>
                    <p style='color: #666; margin: 0;'>Popular Books</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_rating = popular_books['Avg_rating'].mean()
            st.markdown(f"""
                <div style='background: white; padding: 1.5rem; border-radius: 10px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
                    <h2 style='color: #ffd700; margin: 0;'>⭐</h2>
                    <h3 style='color: #333; margin: 0.5rem 0;'>{avg_rating:.2f}</h3>
                    <p style='color: #666; margin: 0;'>Avg Rating</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            total_ratings = popular_books['Num_rating'].sum()
            st.markdown(f"""
                <div style='background: white; padding: 1.5rem; border-radius: 10px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
                    <h2 style='color: #764ba2; margin: 0;'>👥</h2>
                    <h3 style='color: #333; margin: 0.5rem 0;'>{total_ratings:,}</h3>
                    <p style='color: #666; margin: 0;'>Total Ratings</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display popular books in a beautiful grid
        cols_per_row = 5
        for i in range(0, min(100, len(popular_books)), cols_per_row):
            cols = st.columns(cols_per_row)
            for j in range(cols_per_row):
                if i + j < len(popular_books):
                    with cols[j]:
                        book = popular_books.iloc[i + j]
                        
                        # Create a beautiful card
                        st.markdown(f"""
                            <div style='background: white; padding: 1rem; border-radius: 15px; 
                                 box-shadow: 0 8px 16px rgba(0,0,0,0.2); height: 100%;
                                 transition: transform 0.3s ease;'>
                        """, unsafe_allow_html=True)
                        
                        st.image(book['Image-URL-M'], use_container_width=True)
                        
                        title = book['Book-Title'][:40] + '...' if len(book['Book-Title']) > 40 else book['Book-Title']
                        st.markdown(f"**{title}**")
                        st.caption(f"✍️ {book['Book-Author']}")
                        
                        # Star rating (properly scaled)
                        rating = book['Avg_rating']
                        if rating > 5:  # If rating is on 0-10 scale
                            stars = int(round(rating / 2))
                        else:  # If rating is on 0-5 scale
                            stars = int(round(rating))
                        stars = min(5, max(0, stars))  # Ensure stars are between 0-5
                        star_display = "⭐" * stars + "☆" * (5 - stars)
                        st.markdown(f"<span class='rating'>{star_display}</span> <span style='color: #666;'>{rating:.1f}/10 ({book['Num_rating']} ratings)</span>", unsafe_allow_html=True)
                        
                        st.markdown("</div>", unsafe_allow_html=True)
                        st.markdown("<br>", unsafe_allow_html=True)
    
    elif page == "🎯 Get Recommendations":
        st.markdown('<div class="section-header">🎯 Personalized Book Recommendations 🎯</div>', unsafe_allow_html=True)
        
        st.markdown("""
            <div style='background: white; padding: 2rem; border-radius: 15px; margin: 2rem 0; 
                 box-shadow: 0 8px 16px rgba(0,0,0,0.2);'>
                <h3 style='color: #667eea; text-align: center;'>🔍 How It Works</h3>
                <p style='color: #666; text-align: center; font-size: 1.1em;'>
                    Select a book you enjoyed, and our AI will find similar books you'll love! 
                    Our system uses collaborative filtering to analyze reading patterns. 📖✨
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Book selection with beautiful container
        book_list = sorted(pt.index.values)
        
        col1, col2, col3 = st.columns([1, 3, 1])
        with col2:
            selected_book = st.selectbox(
                "🔎 Choose a book you like:",
                options=book_list,
                index=0
            )
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Center the button
            col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
            with col_btn2:
                recommend_btn = st.button("✨ Get Recommendations ✨", type="primary", use_container_width=True)
        
        if recommend_btn:
            with st.spinner('🔮 Finding magical books for you...'):
                recommendations = recommend_books(selected_book, pt, books, similarity_scores)
            
            if recommendations:
                st.balloons()  # Celebration animation!
                
                st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                         padding: 1.5rem; border-radius: 10px; margin: 2rem 0;
                         box-shadow: 0 8px 16px rgba(0,0,0,0.2);'>
                        <h3 style='color: white; text-align: center; margin: 0;'>
                            ✨ Books Similar to "{selected_book}" ✨
                        </h3>
                    </div>
                """, unsafe_allow_html=True)
                
                # Display recommendations in a beautiful grid
                cols_per_row = 4
                for i in range(0, len(recommendations), cols_per_row):
                    cols = st.columns(cols_per_row)
                    for j in range(cols_per_row):
                        if i + j < len(recommendations):
                            with cols[j]:
                                rec = recommendations[i + j]
                                
                                st.markdown("""
                                    <div style='background: white; padding: 1.5rem; border-radius: 15px; 
                                         box-shadow: 0 8px 16px rgba(0,0,0,0.2); 
                                         transition: transform 0.3s ease; height: 100%;'>
                                """, unsafe_allow_html=True)
                                
                                st.image(rec[2], use_container_width=True)
                                
                                title = rec[0][:40] + '...' if len(rec[0]) > 40 else rec[0]
                                st.markdown(f"**{title}**")
                                st.caption(f"✍️ {rec[1]}")
                                
                                st.markdown("</div>", unsafe_allow_html=True)
                                st.markdown("<br>", unsafe_allow_html=True)
            else:
                st.error("😔 Unable to find recommendations. Please try another book.")
    
    # Beautiful footer in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
        <div style='background: white; padding: 1.5rem; border-radius: 10px; margin: 1rem 0;'>
            <h3 style='color: #667eea; text-align: center;'>💡 About</h3>
            <p style='color: #666; text-align: center;'>
                This system uses collaborative filtering and machine learning 
                to provide personalized book recommendations based on user preferences! 🤖📚
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("""
        <div style='text-align: center; color: white; margin-top: 2rem;'>
            <p>Made with ❤️ and ✨</p>
            <p style='font-size: 2em;'>📖 Happy Reading! 📖</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

