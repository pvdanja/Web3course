import { services } from '../data/mockData';
import ServiceCard from '../components/ServiceCard';

export default function ServicesPage() {
    return (
        <div className="service-container">
            <section className="services" id="Services">
                <div className="services-grid">
                    {services.map(service => (
                        <ServiceCard key={service.id} service={service} />
                    ))}
                </div>
            </section>
        </div>
    );
}