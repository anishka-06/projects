
import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup
} from "react-leaflet";

const complaints = [
  {
    id: 1,
    title: "Road Damage",
    location: "Coimbatore",
    status: "Reported",
    position: [11.0168, 76.9558]
  },
  {
    id: 2,
    title: "Garbage Issue",
    location: "Gandhipuram",
    status: "In Progress",
    position: [11.0183, 76.9670]
  },
  {
    id: 3,
    title: "Street Light Issue",
    location: "Peelamedu",
    status: "Resolved",
    position: [11.0260, 77.0020]
  }
];

function MapView() {
  const getStatusColor = (status) => {
    if (status === "Reported") return "#ff4545";
    if (status === "In Progress") return "#e5b83e";
    return "#32c875";
  };

  return (
    <div className="map-section">

      <h2>📍 Public Complaints Map</h2>

      <p>Explore reported public issues by location.</p>

      <MapContainer
        center={[11.0168, 76.9558]}
        zoom={13}
        style={{
          height: "450px",
          width: "100%",
          borderRadius: "12px",
          marginTop: "20px"
        }}
      >

        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {complaints.map((issue) => (
          <CircleMarker
            key={issue.id}
            center={issue.position}
            radius={10}
            pathOptions={{
              color: getStatusColor(issue.status),
              fillColor: getStatusColor(issue.status),
              fillOpacity: 0.8
            }}
          >
            <Popup>
              <strong>{issue.title}</strong>
              <br />
              Location: {issue.location}
              <br />
              Status: {issue.status}
            </Popup>
          </CircleMarker>
        ))}

      </MapContainer>

      <div className="map-legend">
        <span>🔴 Reported</span>
        <span>🟡 In Progress</span>
        <span>🟢 Resolved</span>
      </div>

    </div>
  );
}

export default MapView;
