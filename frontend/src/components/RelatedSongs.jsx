import { Link2 } from "lucide-react";

function RelatedSongs({
  selectedSong,
  similarSongs = [],
  loading = false,
}) {

  // --------------------------------------------------
  // Nothing selected
  // --------------------------------------------------

  if (!selectedSong) {

    return (
      <div className="related-empty">

        <div className="related-icon">
          <Link2 size={22} />
        </div>

        <h3>Related Songs</h3>

        <p>
          Select a song from the left
          to discover related songs.
        </p>

      </div>
    );
  }


  // --------------------------------------------------
  // Selected song + similar songs
  // --------------------------------------------------

  return (
    <div className="related-panel">

      <div className="pane-title">

        <div>
          <h2>Related Songs</h2>

          <p>
            Based on song similarity
          </p>
        </div>

      </div>


      {/* Selected song */}

      <div className="selected-song">

        <div className="selected-label">
          Selected song
        </div>

        <h3>
          {selectedSong.title}
        </h3>

        <div className="themes">

          {(selectedSong.themes || []).map(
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


      {/* Loading */}

      {loading && (

        <div className="coming-soon">

          <span>Finding similar songs...</span>

          <p>
            Sonara is searching the song
            repository.
          </p>

        </div>

      )}


      {/* Similar songs */}

      {!loading && similarSongs.length > 0 && (

        <div className="similar-songs">

          <div className="similar-title">
            Similar songs
          </div>

          {similarSongs.map(
            (song, index) => (

              <div
                className="similar-song"
                key={song.id || `${song.title}-${index}`}
              >

                <div className="similar-rank">
                  {index + 1}
                </div>


                <div className="similar-info">

                  <div className="similar-song-title">
                    {song.title}
                  </div>

                  <div className="themes">

                    {(song.themes || "")
                      .split(",")
                      .map((theme) => (
                        <span
                          className="theme"
                          key={theme.trim()}
                        >
                          {theme.trim()}
                        </span>
                      ))}

                  </div>

                </div>


                <div className="similar-distance">

                  {typeof song.distance === "number"
                    ? song.distance.toFixed(4)
                    : ""}

                </div>

              </div>

            )
          )}

        </div>

      )}


      {/* No results */}

      {!loading && similarSongs.length === 0 && (

        <div className="coming-soon">

          <span>No similar songs found</span>

          <p>
            Sonara could not find related
            songs for this selection.
          </p>

        </div>

      )}

    </div>
  );
}

export default RelatedSongs;