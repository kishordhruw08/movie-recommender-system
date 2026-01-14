<h1 align="center">🎬 Movie Recommender System (Machine Learning Based)</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-1.25-orange" alt="Streamlit">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

<p align="center">
A <strong>Machine Learning powered movie recommendation system</strong> built with Python and Streamlit. 
This app recommends movies based on <em>user-selected inputs</em> using a <strong>precomputed similarity matrix</strong> and displays movie posters via the TMDb API. 
The project uses <strong>real movie data from Kaggle</strong> and demonstrates practical ML integration in web applications.
</p>

<hr>

<h2>🔥 Features</h2>
<ul>
  <li><strong>ML-Based Recommendations:</strong> Suggests movies using similarity scores computed from a Kaggle movie dataset.</li>
  <li><strong>Dynamic Poster Fetching:</strong> Uses TMDb API to display movie posters.</li>
  <li><strong>Graceful Handling of Missing Posters:</strong> Displays a placeholder (<code>no_poster.png</code>) if a poster is unavailable.</li>
  <li><strong>Interactive UI:</strong> Built with Streamlit for easy and responsive user interaction.</li>
  <li><strong>Lightweight & Fast:</strong> Precomputed similarity matrix ensures quick recommendations.</li>
</ul>

<h2>🎯 Tech Stack</h2>
<ul>
  <li><strong>Languages:</strong> Python 3.x</li>
  <li><strong>Libraries:</strong> Streamlit, Pandas, Requests, Pickle</li>
  <li><strong>Data Source:</strong> Kaggle Movie Dataset</li>
  <li><strong>API:</strong> TMDb for movie posters</li>
</ul>

<h2>💡 How It Works</h2>
<ol>
  <li>Load <strong>movies dataset</strong> from Kaggle and filtered while doing EDA (<code>movies.pkl</code>).</li>
  <li>Load <strong>similarity matrix</strong> (<code>similarity.pkl</code>) computed using Machine Learning (e.g., cosine similarity of movie features).</li>
  <li>User inputs/selects a movie.</li>
  <li>Compute top 5 recommended movies using the similarity matrix.</li>
  <li>Fetch movie posters dynamically from TMDb API.</li>
  <li>Display recommendations with posters in a responsive Streamlit interface.</li>
</ol>

<p><strong>Workflow Diagram:</strong></p>
<pre>
User Input → Movie Lookup → Similarity Computation → Recommendation → Poster Fetch → Display
</pre>

<h2>💻 Installation</h2>
<pre>
# Clone the repository
git clone https://github.com/your-username/movie-recommender-system.git
cd movie-recommender-system

# Create and activate virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
</pre>

<h2>📁 Project Structure</h2>
<pre>
movie-recommender-system/
│
├─ app.py                  # Main Streamlit application
├─ similarity.pkl          # Precomputed similarity matrix (Pickle)
├─ movies.pkl              # Kaggle movie dataset (Pickle)
├─ assets/                 # Static assets
│   └─ no_poster.png       # Placeholder for missing movie posters
├─ requirements.txt        # Python dependencies
└─ README.md               # Project documentation
</pre>

<h2>📌 Notes</h2>
<ul>
  <li>Ensure <code>movies.pkl</code> and <code>similarity.pkl</code> are in the same folder as <code>app.py</code>.</li>
  <li>Replace the <strong>TMDb API key</strong> in <code>app.py</code> with your own key for production use.</li>
  <li>For best UI experience, run on the latest Streamlit version.</li>
</ul>

<h2>🔗 Demo</h2>
<p align="center">
  <img src="assets/demo.png" alt="App Screenshot" width="600">
</p>

<h2>🏆 Key Learnings & Skills</h2>
<ul>
  <li>Applied <strong>Machine Learning techniques</strong> for similarity computation.</li>
  <li>Learned <strong>preprocessing and data handling</strong> using Pandas.</li>
  <li>Integrated ML model into a <strong>web application with Streamlit</strong>.</li>
  <li>Worked with <strong>external APIs</strong> for fetching dynamic content.</li>
</ul>

<h2>📄 License</h2>
<p>This project is licensed under the <strong>MIT License</strong>.</p>
