
import MapView from "./MapView";

function AdminDashboard() {
  const complaints = [
    {
      id: "CC001",
      issue: "Road Damage",
      location: "Gandhipuram",
      date: "30 Dec 2026",
      status: "Reported"
    },
    {
      id: "CC002",
      issue: "Garbage Overflow",
      location: "Peelamedu",
      date: "29 Dec 2026",
      status: "In Progress"
    },
    {
      id: "CC003",
      issue: "Water Leakage",
      location: "Singanallur",
      date: "28 Dec 2026",
      status: "Resolved"
    }
  ];

  return (
    <div className="dashboard">

      <div className="dashboard-header">
        <div>
          <h1>CivicCare Dashboard</h1>
          <p>Smart Public Issue Monitoring System</p>
        </div>

        <span className="admin-label">ADMIN PANEL</span>
      </div>

      {/* Statistics */}

      <div className="dashboard-stats">

        <div className="stat-card gold">
          <p>Total Complaints</p>
          <h2>120</h2>
          <span>All complaints</span>
        </div>

        <div className="stat-card red">
          <p>Reported</p>
          <h2>35</h2>
          <span>Waiting for action</span>
        </div>

        <div className="stat-card yellow">
          <p>In Progress</p>
          <h2>25</h2>
          <span>Currently processing</span>
        </div>

        <div className="stat-card green">
          <p>Resolved</p>
          <h2>60</h2>
          <span>Successfully completed</span>
        </div>

      </div>

      {/* Main Dashboard Content */}

      <div className="dashboard-content">

        <div className="complaints-section">

          <h2>Recent Complaints</h2>

          {complaints.map((item) => (
            <div className="complaint-item" key={item.id}>

              <div>
                <h3>{item.issue}</h3>
                <p>{item.id} | {item.location}</p>
                <small>{item.date}</small>
              </div>

              <span className={`status ${item.status.toLowerCase().replace(" ", "-")}`}>
                {item.status}
              </span>

            </div>
          ))}

        </div>

        <div className="map-card">
          <MapView />
        </div>

      </div>

    </div>
  );
}

export default AdminDashboard;
