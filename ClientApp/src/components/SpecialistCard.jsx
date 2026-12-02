export default function SpecialistCard({ doctor }) {
    return (
        <div className="specialist-card">
            <img
                src={doctor.photo}
                alt={doctor.name}
                className="specialist-photo"
                loading="lazy"
                decoding="async"
            />
            <div className="specialist-position">{doctor.position}</div>
            <div className="specialist-background-name"></div>
            <div className="specialist-name">{doctor.name}</div>
        </div>
    );
}