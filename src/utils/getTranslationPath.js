const getTranslationPath = (language, path) => {
  return language === 'fi' ? (path === '/' ? '/fi/' : path) : `/${language}${path}`;
};

export default getTranslationPath;
