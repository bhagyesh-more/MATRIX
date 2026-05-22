export type SignInData = {
  email: string;
  password: string;
};

export type UserProfile = {
  id: string;
  email: string;
  fullName: string;
  role: string;
  permissions: string[];
};
