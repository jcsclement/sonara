import { Music, Search, X } from "lucide-react";

function SongList({
  songs,
  selectedSong,
  onSelectSong,
  searchText,
  onSearchChange,
}) {
  return (
    <div className="song-list-container">

      <div className="pane-title">
        <div>
          <h2>Songs</h2>
          <p>Your song repository</p>
        </div>
      </div>

      <div className="song-search">

        <Search size={15} />

        <input
          type="text"
          value={searchText}
          onChange={(event) =>
            onSearchChange(event.target.value)
          }
          placeholder="Search songs or themes..."
          aria-label="Search songs or themes"
        />

        {searchText && (
          <button
            type="button"
            className="clear-search"
            onClick={() => onSearchChange("")}
            aria-label="Clear search"
          >
            <X size={14} />
          </button>
        )}

      </div>

      <div className="song-list">

        {songs.length === 0 ? (

          <div className="no-search-results">
            <p>No songs found</p>
            <span>
              Try a different song title or theme.
            </span>
          </div>

        ) : (

          songs.map((song, index) => {

            const isSelected =
              selectedSong?.title === song.title;

            return (
              <button
                key={song.title + "-" + index}
                className={
                  "song-item" +
                  (isSelected ? " selected" : "")
                }
                onClick={() => onSelectSong(song)}
              >

                <div className="song-icon">
                  <Music size={16} />
                </div>

                <div className="song-info">

                  <div className="song-title">
                    {song.title}
                  </div>

                  <div className="themes">

                    {(song.themes || []).map(
                      (theme) => (
                        <span
                          className="theme"
                          key={theme}
                        >
                          {theme}
                        </span>
                      )
                    )}

                  </div>

                </div>

              </button>
            );
          })

        )}

      </div>

    </div>
  );
}

export default SongList;