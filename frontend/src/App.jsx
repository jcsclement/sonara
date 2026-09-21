import { useEffect, useState } from "react";
import { Music2, Sparkles } from "lucide-react";
import SongList from "./components/SongList";
import ChatPanel from "./components/ChatPanel";
import RelatedSongs from "./components/RelatedSongs";
import "./App.css";

function App() {
  const [songs, setSongs] = useState([]);
  const [selectedSong, setSelectedSong] = useState(null);
  const [currentPage, setCurrentPage] = useState(1);

  const songsPerPage = 10;

  useEffect(() => {
    fetch("/songs_with_themes.json")
      .then((response) => response.json())
      .then((data) => setSongs(data))
      .catch((error) => {
        console.error("Failed to load songs:", error);
      });
  }, []);

  const totalPages = Math.ceil(songs.length / songsPerPage);

  const startIndex = (currentPage - 1) * songsPerPage;

  const paginatedSongs = songs.slice(
    startIndex,
    startIndex + songsPerPage
  );

  return (
    <div className="app">

      <header className="header">

        <div className="brand">
          <div className="brand-icon">
            <Music2 size={22} />
          </div>

          <div>
            <div className="brand-name">Sonara</div>
            <div className="brand-subtitle">
              Your intelligent song companion
            </div>
          </div>
        </div>

        <div className="header-status">
          <Sparkles size={16} />
          <span>{songs.length} songs</span>
        </div>

      </header>


      <main className="workspace">

        {/* LEFT PANE */}

        <aside className="left-pane">

          <SongList
            songs={paginatedSongs}
            selectedSong={selectedSong}
            onSelectSong={setSelectedSong}
          />

          <div className="pagination">

            <button
              disabled={currentPage === 1}
              onClick={() => setCurrentPage(currentPage - 1)}
            >
              ‹
            </button>

            <span>
              {currentPage} / {totalPages || 1}
            </span>

            <button
              disabled={currentPage === totalPages}
              onClick={() => setCurrentPage(currentPage + 1)}
            >
              ›
            </button>

          </div>

        </aside>


        {/* CENTER PANE */}

        <section className="center-pane">

          <ChatPanel />

        </section>


        {/* RIGHT PANE */}

        <aside className="right-pane">

          <RelatedSongs selectedSong={selectedSong} />

        </aside>

      </main>


      <footer className="footer">
        Sonara • AI-powered song discovery
      </footer>

    </div>
  );
}

export default App;