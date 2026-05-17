import BSTRenderer from './BSTRenderer';
import HeapRenderer from './HeapRenderer';
import TrieRenderer from './TrieRenderer';
import StackQueueRenderer from './StackQueueRenderer';

export default function StructureCanvas({ structure, snapshot }) {
  if (structure === 'bst') return <BSTRenderer snapshot={snapshot} />;
  if (structure === 'heap') return <HeapRenderer snapshot={snapshot} />;
  if (structure === 'trie') return <TrieRenderer snapshot={snapshot} />;
  if (structure === 'stack' || structure === 'queue') return <StackQueueRenderer snapshot={snapshot} />;
  return null;
}
