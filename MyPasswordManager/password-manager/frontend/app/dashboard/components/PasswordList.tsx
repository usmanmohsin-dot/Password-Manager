import React from 'react';

interface Password {
  id: number;
  name: string;
  password: string;
}

interface PasswordListProps {
  passwords: Password[];
  onDelete: (id: number) => void;
}

const PasswordList: React.FC<PasswordListProps> = ({ passwords, onDelete }) => {
  return (
    <div>
      <h2>Your Saved Passwords</h2>
      <ul>
        {passwords.map((password) => (
          <li key={password.id}>
            <span>{password.name}</span>
            <button onClick={() => onDelete(password.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default PasswordList;