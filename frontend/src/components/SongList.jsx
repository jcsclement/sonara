import { Music } from "lucide-react";

function SongList({ songs, selectedSong, onSelectSong }) {

  return (
    <div className="song-list-container">

      <div className="pane-title">
        <div>
          <h2>Songs</h2>
          <p>Your song repository</p>
        </div>
      </div>

      <div className="song-list">

        {songs.map((song, index) => {

          const isSelected =
            selectedSong?.title === song.title;

          return (
            <button
              key={`${song.title}-${index}`}
              className={`song-item ${
                isSelected ? "selected" : ""
              }`}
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

                  {(song.themes || []).map((theme) => (
                    <span
                      className="theme"
                      key={theme}
                    >
                      {theme}
                    </span>
                  ))}

                </div>

              </div>

            </button>
          );

        })}

      </div>

    </div>
  );
}

export default SongList;