import { Link2 } from "lucide-react";

function RelatedSongs({ selectedSong }) {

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


  return (
    <div className="related-panel">

      <div className="pane-title">
        <div>
          <h2>Related Songs</h2>
          <p>Based on themes</p>
        </div>
      </div>

      <div className="selected-song">

        <div className="selected-label">
          Selected song
        </div>

        <h3>{selectedSong.title}</h3>

        <div className="themes">

          {(selectedSong.themes || []).map((theme) => (
            <span
              className="theme"
              key={theme}
            >
              {theme}
            </span>
          ))}

        </div>

      </div>


      <div className="coming-soon">

        <span>Coming next</span>

        <p>
          Sonara will find songs with
          related themes here.
        </p>

      </div>

    </div>
  );
}

export default RelatedSongs;