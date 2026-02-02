import React, { useState } from 'react';

const PasswordForm = ({ onSubmit, initialData }) => {
    const [title, setTitle] = useState(initialData ? initialData.title : '');
    const [username, setUsername] = useState(initialData ? initialData.username : '');
    const [password, setPassword] = useState(initialData ? initialData.password : '');
    const [notes, setNotes] = useState(initialData ? initialData.notes : '');

    const handleSubmit = (e) => {
        e.preventDefault();
        onSubmit({ title, username, password, notes });
        setTitle('');
        setUsername('');
        setPassword('');
        setNotes('');
    };

    return (
        <form onSubmit={handleSubmit} className="password-form">
            <div>
                <label htmlFor="title">Title</label>
                <input
                    type="text"
                    id="title"
                    value={title}
                    onChange={(e) => setTitle(e.target.value)}
                    required
                />
            </div>
            <div>
                <label htmlFor="username">Username</label>
                <input
                    type="text"
                    id="username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    required
                />
            </div>
            <div>
                <label htmlFor="password">Password</label>
                <input
                    type="password"
                    id="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />
            </div>
            <div>
                <label htmlFor="notes">Notes</label>
                <textarea
                    id="notes"
                    value={notes}
                    onChange={(e) => setNotes(e.target.value)}
                />
            </div>
            <button type="submit">{initialData ? 'Update' : 'Add'} Password</button>
        </form>
    );
};

export default PasswordForm;