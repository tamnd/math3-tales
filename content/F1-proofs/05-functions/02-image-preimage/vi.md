---
title: Áo của ai treo ở đó?
form: 2
quote: "Nếu gặp một ông vừa hát vừa thổi kèn cùng một lúc, xin nhắc ông ấy nhớ thở."
by: "Mảnh giấy trên quầy, chữ của Oliver"
---

"Dàn nhạc: móc 1, 3, 4. Dàn hợp xướng: móc 4, 5." Tối thứ Ba, hai mảnh giấy ấy nằm trên quầy gửi áo của nhà hát, và Oliver càng đọc càng thấy hồi hộp. Người viết là ông Loxenn, người giữ áo già chưa từng phí một giọt mực.

Hai mảnh giấy dùng cho lúc tan buổi diễn. Trên thanh treo ngắn cạnh cửa có sáu chiếc áo, ba chiếc của dàn nhạc, ba chiếc của dàn hợp xướng. Sau bài hát cuối, người ta sẽ chở áo ra ngoài bằng hai xe đẩy, một xe cho nhạc công, một xe cho ca sĩ, và mảnh giấy cho biết phải tới những móc nào.

Oliver nhìn mảnh thứ nhất, rồi nhìn mảnh thứ hai. Móc 4 có mặt ở cả hai. Thế thì phải có người vừa ở dàn nhạc vừa ở dàn hợp xướng, cậu bảo cô bé Alice. Trong nhà hát này có người đàn được, hát được trong cùng một vở, có khi còn cùng một lúc, và chính Oliver sẽ tìm ra người ấy.

Móc có tên trên cả hai mảnh giấy thì có chắc là có chiếc áo thuộc cả hai nhóm không?

## Người vừa hát vừa thổi kèn

Bếp lò đứng ngay dưới móc 3 và móc 4. Oliver ngồi nấp sau bếp, ngước nhìn móc 4 và chờ. Đồng hồ điểm chín tiếng, giờ nghỉ giữa buổi bắt đầu. Có hai ông cùng bước xuống cầu thang, một ông gầy kẹp cây kèn dưới nách, một ông béo vừa đi vừa ngân nga. Ông nào cũng với tay lên móc 4, ông nào cũng lấy khăn tay trong túi chiếc áo của riêng mình, rồi cả hai lại đi lên.

![Hình 1. Thanh treo ngắn vào tối thứ Ba. Có sáu chiếc áo và sáu cái móc, nhưng có hai móc phải mang hai áo mỗi móc, còn hai móc bỏ trống.](figs/01-vi.svg)

::: {.verse}
**Người vừa hát vừa thổi kèn**

| Chờ ai tài nhất trên đời,
| vừa ngân tiếng hát, vừa chơi kèn đồng.
| Chín giờ còn ngóng còn trông,
| xuống thang lại có hai ông đi cùng.
|
| Ông kèn, ông hát ung dung,
| mỗi người một áo, treo chung móc này.
:::

Một ông nhạc công gầy và một ông giọng nam cao béo treo áo chung một móc, bí mật chỉ có thế. Hai mảnh giấy của ông Loxenn hoàn toàn đúng. Câu mà Oliver rút ra từ hai mảnh giấy thì sai. Muốn biết sai từ đâu, phải vẽ các mũi tên ra.

## Những chiếc áo này đi đâu?

Ở mục 5.1, một danh sách cho mỗi chiếc áo đúng một cái móc được gọi là hàm. Ta gọi hàm ở đây là $h$, chữ đầu của *hook*, tiếng Anh nghĩa là cái móc. Vậy là $h(\text{kèn})=4$, trong đó "kèn" là chiếc áo của ông thổi kèn.

![Hình 2. Hàm h. Ba chiếc áo phía trên thuộc dàn nhạc, ba chiếc phía dưới thuộc dàn hợp xướng. Hai nhóm chỉ gặp nhau ở phía bên phải.](figs/02-vi.svg)

Ông Loxenn không hỏi về một chiếc áo. Ông lấy cả một tập hợp áo rồi gom tất cả các móc của chúng lại. Tập hợp các móc ấy gọi là **ảnh** của tập hợp áo, và được viết bằng chính chữ cái kia: $h(\text{dàn nhạc})=\{1,3,4\}$ và $h(\text{hợp xướng})=\{4,5\}$. Ba chiếc áo của dàn hợp xướng chỉ cho hai cái móc, vì giọng nữ cao và giọng nữ trầm treo chung móc 5, mà một tập hợp thì không kể thứ gì hai lần.

Bây giờ đã thấy chỗ sai. Không chiếc áo nào thuộc cả hai nhóm, nên tập hợp "vừa dàn nhạc vừa hợp xướng" là tập rỗng, và ảnh của tập rỗng cũng rỗng. Thế mà hai ảnh lại có chung móc 4. Khi những chiếc áo khác nhau cùng tới một cái móc thì các mũi tên của chúng gặp nhau, và chỉ nhìn cái móc thì chẳng ai biết được chúng đến từ hai phía khác nhau.

Có một chiều thì vẫn chắc chắn. Giả sử có một ông thổi sáo hát luôn trong dàn hợp xướng. Áo của ông thuộc cả hai nhóm, nên cái móc của áo ấy phải có trên cả hai mảnh giấy. Vì vậy ảnh của phần chung bao giờ cũng nằm trong phần chung của hai ảnh. Ảnh ấy có thể nhỏ hơn, và tối nay đã nhỏ hơn thật: một bên không có móc nào, một bên có móc 4.

Với chữ "hoặc" thì chẳng có gì rắc rối. Cả sáu chiếc áo gộp lại dùng các móc 1, 3, 4 và 5. Đó đúng là những số có trên mảnh giấy thứ nhất hoặc mảnh thứ hai.

## Những chiếc áo nào đã đến đây?

Alice hỏi câu hỏi kia. Cô đặt ngón tay lên một cái móc và hỏi những chiếc áo nào đã đến đó. Đây là một loại câu hỏi khác, và ông Loxenn có ngay việc để dùng. Móc 3 và móc 4 ở ngay trên bếp lò, nên áo ở đó ấm. Móc 4 và móc 5 nằm dưới một đường ống bị rỉ nước, nên áo ở đó ướt. Những chiếc áo nào vừa ấm **vừa** ướt?

![Hình 3. Móc ấm là 3 và 4, móc ướt là 4 và 5, cùng những chiếc áo treo trên đó.](figs/03-vi.svg)

Với một tập hợp móc, tập hợp gồm tất cả những chiếc áo treo trên các móc ấy gọi là **tạo ảnh**. Người ta viết tạo ảnh bằng một số $-1$ nhỏ, nên những chiếc áo ở móc ấm là $h^{-1}(\{3,4\})$. Đọc là "những chiếc áo đi tới 3 hoặc 4".

| Các móc | Những chiếc áo treo ở đó |
|---|---|
| ấm: 3, 4 | đàn hạc, kèn, nam cao |
| ướt: 4, 5 | kèn, nam cao, nữ cao, nữ trầm |
| vừa ấm vừa ướt: 4 | kèn, nam cao |
| ấm hoặc ướt: 3, 4, 5 | đàn hạc, kèn, nam cao, nữ cao, nữ trầm |
| không ấm: 1, 2, 5, 6 | trống, nữ cao, nữ trầm |

Oliver bây giờ đã cẩn thận hơn. Cậu lấy hai hàng đầu và tìm những chiếc áo có mặt ở cả hai. Cậu tìm ra kèn và nam cao, và hàng thứ ba cũng nói đúng như thế. Hàng thứ tư là hai hàng đầu gộp lại. Hàng thứ năm gồm đúng những chiếc áo vắng mặt ở hàng đầu. Lần này chẳng có gì sai, và cậu muốn biết vì sao lại không thể sai.

Lý do nằm ở lời hứa của mục 5.1: mỗi chiếc áo có đúng một cái móc. Áo ấm thì móc của áo là móc ấm. Áo ướt thì móc của áo là móc ướt. Nhưng áo chỉ có một cái móc, nên chính cái móc ấy vừa ấm vừa ướt. Hai chiếc áo khác nhau gặp nhau trên một cái móc thì được, còn một chiếc áo ở trên hai cái móc thì không.

Với "hoặc" và "không", ta cũng chỉ cần hỏi cái móc duy nhất ấy. Áo của giọng nữ cao treo ở móc 5. Móc này ướt, vậy là "ấm hoặc ướt", nên chiếc áo thuộc hàng thứ tư. Áo của ông đánh trống treo ở móc 1. Móc này không ấm, mà áo chẳng có móc nào khác, nên chiếc áo thuộc hàng "không ấm".

## Đi rồi về

"Thế thì cháu xếp xe như sau," Oliver nói. "Cháu hỏi dàn nhạc treo ở những móc nào, rồi lấy hết áo trên những móc ấy."

Hai bạn thử trên giấy trước, và may mà thử. Dàn nhạc có các móc 1, 3 và 4. Từ những móc ấy lấy xuống được áo của trống, đàn hạc, kèn và cả nam cao. Suýt nữa thì ông nam cao, hay ít nhất là chiếc áo của ông, bị chở đi cùng các nhạc công.

![Hình 4. Đi rồi về, từ hai phía. Ở trên, chiếc áo treo chung móc dắt về một chiếc áo lạ. Ở dưới, một cái móc trống bị mất.](figs/04-vi.svg)

| Đường đi | Bắt đầu | Tới nơi | Quay về | Chuyện gì xảy ra |
|---|---|---|---|---|
| Bắt đầu từ áo | kèn | móc 4 | kèn, nam cao | thêm một chiếc áo lạ, vì móc 4 là móc chung |
| Bắt đầu từ móc | móc 5, 6 | nữ cao, nữ trầm | móc 5 | mất móc 6, vì ở đó chẳng treo gì |

Bắt đầu từ áo thì lúc về có đủ những chiếc áo ban đầu, và có thể thừa. Bắt đầu từ móc thì lúc về không có thêm gì mới, và có thể thiếu. Trường hợp thứ nhất là tại móc chung, trường hợp thứ hai là tại móc trống.

Cho nên số $-1$ nhỏ kia hứa ít hơn vẻ ngoài của nó. Ký hiệu ấy không nói rằng có một hàm dẫn từ cái móc về chiếc áo. Móc 4 có hai chiếc áo, móc 6 chẳng có chiếc nào. Tạo ảnh lách chuyện ấy bằng một mẹo nhỏ: ta đưa vào một tập hợp móc và nhận lại một tập hợp áo. Nếu ở đó chẳng treo gì, câu trả lời là tập rỗng, và đó là một câu trả lời thành thật.

## Cũng chuyện ấy, trên một đường cong

Các con số cũng treo chung móc. Hãy lấy quy tắc $n\mapsto n^2$ trên các số nguyên, kể cả số âm. Khi ấy $-1$ và $1$ cùng đi tới 1. Hai tập hợp $\{-1\}$ và $\{1\}$ không có số nào chung, vậy mà ảnh của chúng lại bằng nhau. Đó lại là ông thổi kèn và ông nam cao.

| Câu hỏi về bình phương | Trả lời | Vì sao |
|---|---|---|
| Những số nào đi tới 4? | $-2$ và $2$ | cả hai đều có bình phương bằng 4 |
| Những số nào đi tới $-1$? | tập rỗng | bình phương không bao giờ âm |
| Đoạn từ $-1$ đến $2$ đi tới đâu? | tới đoạn từ $0$ đến 4 | chỗ thấp nhất nằm giữa hai đầu |

Hàng cuối nói về mọi số thực của đoạn ấy, và hàng này có bẫy. Hai đầu $-1$ và $2$ có bình phương là 1 và 4, nên lúc đầu Oliver nói "từ 1 đến 4". Nhưng đi từ $-1$ đến $2$ thì phải đi qua $0$, và ở đó bình phương bằng $0$.

![Hình 5. Ảnh của đoạn từ −1 đến 2 qua phép bình phương. Đường cong xuống tới 0 rồi mới leo lên 4.](figs/05-vi.svg)

Mỗi lần tìm trong máy tính là một lần ta hỏi tạo ảnh. Mỗi tấm hình có đúng một ngày chụp, và "mọi tấm hình chụp trong tháng Năm" là tạo ảnh của các ngày trong tháng Năm. Ta có thể yêu cầu "chụp trong tháng Năm, và không phải Chủ nhật", rồi máy cứ xét riêng từng điều kiện và so các kết quả với nhau sau cùng. Máy vẫn tìm đúng, vì tạo ảnh giữ được "và", "hoặc", "không".

## Con đường đã đi

![Hình 6. Hai câu hỏi, và mỗi câu hỏi giữ được những gì.](figs/06-vi.svg)

::: {.verse}
**Hai câu hỏi**

| Hai danh sách có móc chung,
| mà không chiếc áo nào cùng đôi bên.
| Hỏi từ cái móc, chẳng quên:
| "và", "không" cùng "hoặc" vẫn bền cả ba.
| Vì rằng mỗi áo trong nhà
| chỉ treo một móc, đâu mà có hai.
:::

Oliver ghi tên từng chiếc áo bên cạnh các móc trên giấy của ông Loxenn, và hai xe đẩy được xếp không sai một chiếc. Vừa lúc ấy một vị khách đến muộn hớt hải chạy xuống cầu thang, chìa ra một tấm vé nhỏ có ghi con số. Từ tấm vé phải tìm ra chiếc áo, rồi từ chiếc áo phải tìm ra cái móc. Vậy là một quy tắc nối tiếp một quy tắc. Có thể gộp cả hai thành một quy tắc duy nhất không?

## Bí mật toán học

Bốn ký hiệu giúp ta viết gọn. $S\subseteq A$ nghĩa là "mọi phần tử của $S$ đều thuộc $A$", $T\cap U$ gồm những gì thuộc cả hai tập hợp, $T\cup U$ gồm những gì thuộc ít nhất một trong hai, còn $B\setminus T$ gồm những gì thuộc $B$ mà không thuộc $T$. Tập hợp $S'$, đọc là "S phẩy", là một tập hợp thứ hai bên cạnh $S$.

> **Ảnh.** Cho hàm $f:A\to B$ và $S\subseteq A$. Ảnh của $S$ là tập hợp $f(S)$ gồm mọi giá trị $f(a)$ với $a\in S$. Đó là một tập con của $B$.
>
> **Tạo ảnh.** Với $T\subseteq B$, tạo ảnh của $T$ là tập hợp $f^{-1}(T)$ gồm mọi $a\in A$ mà $f(a)\in T$. Đó là một tập con của $A$, và có thể rỗng. Hàm nào cũng có tạo ảnh.
>
> **Tạo ảnh giữ được tất cả.** Với mọi $T,U\subseteq B$:
>
> $$\begin{gathered}f^{-1}(T\cap U)=f^{-1}(T)\cap f^{-1}(U)\\ f^{-1}(T\cup U)=f^{-1}(T)\cup f^{-1}(U)\\ f^{-1}(B\setminus T)=A\setminus f^{-1}(T)\end{gathered}$$
>
> Chứng minh dòng thứ nhất: $a$ thuộc vế trái khi và chỉ khi $f(a)$ thuộc $T$ và thuộc $U$, mà điều này có nghĩa là $a$ thuộc vế phải. Với hai dòng sau, thay chữ "và" bằng "hoặc" và "không".
>
> **Ảnh giữ được "hoặc".** Với mọi $S,S'\subseteq A$ ta có $f(S\cup S')=f(S)\cup f(S')$, nhưng chỉ có $f(S\cap S')\subseteq f(S)\cap f(S')$. Trong mệnh đề thứ hai, hai vế bằng nhau với mọi $S$ và $S'$ khi và chỉ khi không có hai phần tử nào của $A$ chung một giá trị.
>
> **Đi rồi về.** Luôn có $S\subseteq f^{-1}(f(S))$ và $f(f^{-1}(T))\subseteq T$.

Câu "khi và chỉ khi" về ảnh có một lý do ngắn. Nếu $a$ và $a'$ chung một giá trị, hãy lấy $S=\{a\}$ và $S'=\{a'\}$: không có gì thuộc cả hai tập hợp, nhưng giá trị kia thuộc cả hai ảnh. Còn nếu không có móc chung, thì một cái móc nằm trong cả hai danh sách chỉ có một chiếc áo, và chính chiếc áo ấy phải thuộc cả hai nhóm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ảnh $f(S)$ | Những cái móc trên mảnh giấy của ông Loxenn | Để biết cả một nhóm đi tới đâu |
| Tạo ảnh $f^{-1}(T)$ | Tất cả áo trên các móc ấm | Để tìm mọi thứ có câu trả lời cho trước |
| Tạo ảnh giữ được "và" | Mỗi chiếc áo có một cái móc | Để xét riêng từng điều kiện |
| Ảnh có thể làm mất "và" | Kèn và nam cao trên móc 4 | Để nhớ rằng chung móc chưa phải là chung áo |
| Đi rồi về | Chiếc áo lạ trên xe đẩy, cái móc trống bị quên | Để thấy móc chung và móc trống gây ra chuyện gì |

## Thử nghĩ xem

1. Một hàm cho ứng với mỗi từ tiếng Anh số chữ cái của từ ấy. Các từ là cat, hat, coat, hook và umbrella. Ảnh của tập hợp {cat, hat, coat} là gì? Tạo ảnh của $\{4\}$ và của $\{5\}$ là gì?
2. Trong một trường học, mỗi học sinh có một tháng sinh. Câu lạc bộ cờ và đội hợp xướng đều có người sinh vào tháng Năm. Có chắc là có một học sinh ở cả hai nơi không?
3. Vì sao tạo ảnh của $\{4\}$ và tạo ảnh của $\{5\}$ không bao giờ có phần tử chung, dù hàm đã cho là hàm nào?

::: {.answers}
**Lời giải.** 1. Ảnh là $\{3,4\}$, vì cat và hat cùng đi tới 3. Tạo ảnh của $\{4\}$ là {coat, hook}. Tạo ảnh của $\{5\}$ là tập rỗng. 2. Không chắc. Tháng Năm có trong cả hai danh sách, nhưng có thể do hai học sinh khác nhau. Lại là cái móc số 4. 3. Một phần tử chung sẽ có giá trị 4, lại có giá trị 5. Mà hàm chỉ cho mỗi phần tử một giá trị. Viết bằng ký hiệu: $f^{-1}(\{4\})\cap f^{-1}(\{5\})=f^{-1}(\{4\}\cap\{5\})$, đó là tạo ảnh của tập rỗng, và tạo ảnh ấy rỗng.
:::

## Ghi chú lịch sử

**Ba câu trả lời và một con người.** Năm 2000, Latanya Sweeney đặt câu hỏi: ở Hoa Kỳ, có bao nhiêu người nấp sau cùng ba câu trả lời là mã bưu chính, ngày sinh và giới tính? Bà dùng số liệu của cuộc điều tra dân số năm 1990. Với 216 trong số 248 triệu người, tức 87 phần trăm, ba câu trả lời ấy nhiều khả năng chỉ ứng với một người duy nhất. Bà còn mua danh sách cử tri của Cambridge, bang Massachusetts, với giá hai mươi đô la, trong đó có họ tên nằm bên cạnh chính ba câu trả lời kia. Vì thế một danh sách không ghi tên vẫn có thể làm lộ tên. Nói theo lời của truyện này: tạo ảnh của ba câu trả lời thường chỉ là một người duy nhất.

*Nguồn: L. Sweeney, "Simple Demographics Often Identify People Uniquely", Carnegie Mellon University, Data Privacy Working Paper 3, 2000.*

**Từ của Dedekind.** Năm 1888, Richard Dedekind xuất bản một cuốn sách bàn xem số là gì. Trong sách, ông nói về "ánh xạ" của một tập hợp, tiếng Đức là *Abbildung*, cũng là từ chỉ hình minh họa trong một cuốn sách. Một vật thì có hình của vật ấy, và một tập hợp vật cũng có hình của cả tập hợp. José Ferreirós nhận xét rằng Dedekind khi ấy đã có ảnh, ánh xạ đồng nhất, phép hợp các ánh xạ, và những ánh xạ mà các vật khác nhau có ảnh khác nhau. Chỉ còn thiếu mũi tên. Khi ta gọi các móc của dàn nhạc là "ảnh", ta đang dùng cách nói của ông.

*Nguồn: J. Miller, "Earliest Uses of Function Symbols", MacTutor History of Mathematics, có nhận xét của J. Ferreirós.*
