import React, { useEffect, useState } from 'react';
import PasswordList from './components/PasswordList';
import PasswordForm from './components/PasswordForm';

const Dashboard = () => {
    const [passwords, setPasswords] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchPasswords = async () => {
            try {
                const response = await fetch('/api/passwords');
                const data = await response.json();
                setPasswords(data);
            } catch (error) {
                console.error('Error fetching passwords:', error);
            } finally {
                setLoading(false);
            }
        };

        fetchPasswords();
    }, []);

    const handleAddPassword = (newPassword) => {
        setPasswords((prevPasswords) => [...prevPasswords, newPassword]);
    };

    return (
        <div>
            <h1>Password Manager Dashboard</h1>
            {loading ? (
                <p>Loading...</p>
            ) : (
                <>
                    <PasswordForm onAddPassword={handleAddPassword} />
                    <PasswordList passwords={passwords} />
                </>
            )}
        </div>
    );
};

export default Dashboard;