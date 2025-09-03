const API_KEY = "3301d68a905aaa0b7f161335ba4ea157";  
const BASE_URL = "https://api.themoviedb.org/3";

// Mood → Genre mapping
const moodGenres = {
  Happy: 35,       // Comedy
  Sad: 18,         // Drama
  Funny: 35,       // Comedy
  Thrilled: 53,    // Thriller
  Excited: 28,     // Action
  Thoughtful: 99   // Documentary
};

function showMovies(mood) {
  const movieList = document.getElementById("movieList");


  const genreId = moodGenres[mood];
  if (!genreId) {
    movieList.innerHTML += "<p>No movies found!</p>";
    return;
  }

  // ✅ Fetch movies from TMDB
  fetch(`${BASE_URL}/discover/movie?api_key=${API_KEY}&with_genres=${genreId}&sort_by=popularity.desc`)
    .then(res => res.json())
    .then(data => {
      if (data.results && data.results.length > 0) {
        data.results.slice(0, 18).forEach(movie => {  // show top 6
          const poster = movie.poster_path 
              ? `https://image.tmdb.org/t/p/w500${movie.poster_path}` 
              : "https://via.placeholder.com/200x300";
          
          movieList.innerHTML += `
            <div class="card">
              <img src="${poster}" alt="${movie.title}">
              <h3>${movie.title}</h3>
              <p>${movie.overview ? movie.overview.substring(0,100) : "No description"}...</p>
            </div>
          `;
        });
      } else {
        movieList.innerHTML += "<p>No movies available for this mood.</p>";
      }
    })
    .catch(err => {
      console.error("TMDB Fetch Error:", err);
      movieList.innerHTML += "<p>Error fetching movies.</p>";
    });
}

// Placeholder (connect to backend later)
function signupUser() {
  alert("Signup feature will connect to backend later!");
}

function loginUser() {
  alert("Login feature will connect to backend later!");
}
