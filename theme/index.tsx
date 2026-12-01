import {
  Search as DefaultSearch,
} from '@rspress/core/theme-original';
import { Search as AlgoliaSearch } from '@rspress/plugin-algolia/runtime';
import './minimal.css';

declare const __ALGOLIA_APP_ID__: string;
declare const __ALGOLIA_API_KEY__: string;
declare const __ALGOLIA_INDEX__: string;

const appId = typeof __ALGOLIA_APP_ID__ === 'string' ? __ALGOLIA_APP_ID__ : '';

const Search = () => {
  if (!appId) {
    return <DefaultSearch />;
  }
  return (
    <AlgoliaSearch
      docSearchProps={{
        appId,
        apiKey: __ALGOLIA_API_KEY__,
        indexName: __ALGOLIA_INDEX__,
      }}
    />
  );
};

export { Search };
export * from '@rspress/core/theme-original';
