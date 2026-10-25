import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { useState } from 'react'; 
import Header from './components/Header';
import Footer from './components/Footer';
import ServicesPage from './pages/ServicesPage';
import SpecialistsPage from './pages/SpecialistsPage';
import ServiceInfoPage from './pages/ServiceInfoPage';
import HomePage from './pages/HomePage';
import AppointmentModal from './components/AppointmentModal';


import './styles/main.css';
import './styles/services.css';
import './styles/specialist.css';
import './styles/modal.css'; 

function App() {
  
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [selectedService, setSelectedService] = useState('');

    const openModal = (serviceName = '') => {
        setSelectedService(serviceName);
        setIsModalOpen(true);
    };

    return (
        <Router>
            <div style={{ display: 'flex', flexDirection: 'column', minHeight: '100vh', width: '100%' }}>
                <Header />
                <main style={{ flex: 1 }}>
                    <Routes>
                        <Route path="/" element={<HomePage />} />
                        {/*  */}
                        <Route path="/services" element={<ServicesPage onBook={openModal} />} />
                        <Route path="/services/:id" element={<ServiceInfoPage onBook={openModal} />} />
                        <Route path="/specialists" element={<SpecialistsPage />} />
                    </Routes>
                </main>
                <Footer />

                {/* модалка */}
                <AppointmentModal
                    isOpen={isModalOpen}
                    onClose={() => setIsModalOpen(false)}
                    initialService={selectedService}
                />
            </div>
        </Router>
    );
}

export default App;