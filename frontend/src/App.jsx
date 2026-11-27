import { useEffect, useState } from "react";
import { Music2, Sparkles, Sun, Moon } from "lucide-react";
import SongList from "./components/SongList";
import ChatPanel from "./components/ChatPanel";
import RelatedSongs from "./components/RelatedSongs";
import "./App.css";

function App() {
  const [songs, setSongs] = useState([]);
  const [selectedSong, setSelectedSong] = useState(null);

  const [similarSongs, setSimilarSongs] = useState([]);
  const [loadingSimilar, setLoadingSimilar] = useState(false);

  const [searchText, setSearchText] = useState("");
  const [currentPage, setCurrentPage] = useState(1);

  const [darkMode, setDarkMode] = useState(() => {
  return localStorage.getItem("sonara-theme") === "dark";
  });

  const songsPerPage = 10;

  useEffect(() => {
    fetch("/songs_with_themes.json")
      .then((response) => {
        if (!response.ok) {
          throw new Error(
            "Failed to load songs: " + response.status
          );
        }

        return response.json();
      })
      .then((data) => {
        setSongs(data);
      })
      .catch((error) => {
        console.error("Failed to load songs:", error);
      });
  }, []);

  useEffect(() => {
  document.documentElement.setAttribute(
    "data-theme",
    darkMode ? "dark" : "light"
  );

  localStorage.setItem(
    "sonara-theme",
    darkMode ? "dark" : "light"
  );
}, [darkMode]);

  const normalizedSearch = searchText.trim().toLowerCase();

  const filteredSongs = songs.filter((song) => {
    if (!normalizedSearch) {
      return true;
    }

    const title = (song.title || "").toLowerCase();

    const themes = Array.isArray(song.themes)
      ? song.themes.join(" ").toLowerCase()
      : (song.themes || "").toLowerCase();

    return (
      title.includes(normalizedSearch) ||
      themes.includes(normalizedSearch)
    );
  });

  const totalPages = Math.ceil(
    filteredSongs.length / songsPerPage
  );

  const safeCurrentPage = Math.min(
    currentPage,
    Math.max(totalPages, 1)
  );

  const startIndex =
    (safeCurrentPage - 1) * songsPerPage;

  const paginatedSongs = filteredSongs.slice(
    startIndex,
    startIndex + songsPerPage
  );

  function handleSearchChange(value) {
    setSearchText(value);
    setCurrentPage(1);
  }

  async function handleSelectSong(song) {
    setSelectedSong(song);
    setSimilarSongs([]);
    setLoadingSimilar(true);

    try {
      const response = await fetch(
        "http://localhost:8000/api/similar",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            song_title: song.title,
            number_of_results: 4,
          }),
        }
      );

      if (!response.ok) {
        throw new Error(
          "Similarity search failed: " + response.status
        );
      }

      const data = await response.json();

      console.log("Similar songs:", data);

      setSimilarSongs(data.songs || []);
    } catch (error) {
      console.error(
        "Failed to find similar songs:",
        error
      );

      setSimilarSongs([]);
    } finally {
      setLoadingSimilar(false);
    }
  }

  return (
    <div className="app">

      <header className="header">

        <div className="brand">

          <div className="brand-icon">
            <Music2 size={22} />
          </div>

          <div>
            <div className="brand-name">
              Sonara
            </div>

            <div className="brand-subtitle">
              Your intelligent song companion
            </div>
          </div>

        </div>

<div className="header-actions">

  <div className="header-status">

    <Sparkles size={16} />

    <span>
      {songs.length} songs
    </span>

  </div>

  <button
    type="button"
    className="theme-toggle"
    onClick={() => setDarkMode(!darkMode)}
    aria-label={
      darkMode
        ? "Switch to day mode"
        : "Switch to night mode"
    }
    title={
      darkMode
        ? "Switch to day mode"
        : "Switch to night mode"
    }
  >
    {darkMode ? (
      <Sun size={16} />
    ) : (
      <Moon size={16} />
    )}
  </button>

</div>

      </header>

      <main className="workspace">

        <aside className="left-pane">

          <SongList
            songs={paginatedSongs}
            selectedSong={selectedSong}
            onSelectSong={handleSelectSong}
            searchText={searchText}
            onSearchChange={handleSearchChange}
          />

          <div className="pagination">

            <button
              disabled={safeCurrentPage === 1}
              onClick={() =>
                setCurrentPage(safeCurrentPage - 1)
              }
            >
              ‹
            </button>

            <span>
              {safeCurrentPage} / {totalPages || 1}
            </span>

            <button
              disabled={
                safeCurrentPage === totalPages ||
                totalPages === 0
              }
              onClick={() =>
                setCurrentPage(safeCurrentPage + 1)
              }
            >
              ›
            </button>

          </div>

        </aside>

        <section className="center-pane">
          <ChatPanel />
        </section>

        <aside className="right-pane">

          <RelatedSongs
            selectedSong={selectedSong}
            similarSongs={similarSongs}
            loading={loadingSimilar}
          />

        </aside>

      </main>

      <footer className="footer">
        Sonara • AI-powered song discovery
      </footer>

    </div>
  );
}

export default App;