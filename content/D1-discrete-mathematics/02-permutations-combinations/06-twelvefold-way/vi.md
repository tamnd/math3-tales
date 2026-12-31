---
title: Mười hai ngăn kéo
form: 2
quote: "Tôi hỏi một câu ngắn và nhận được bốn bức điện. Tôi cất cả bốn vào mũ, vì đến giờ chỉ mỗi chuyện mũ là đã ngã ngũ."
by: "Thị trưởng, trên sân ga"
---

Buổi sáng sau bữa tiệc, cờ nằm trong giỏ quần áo giặt, vì ông Fendrisk cần chiếc tủ cho một việc lớn hơn. Mỗi loại câu hỏi phải có một ngăn kéo riêng, cả thảy mười hai ngăn, và ông đã cắt sẵn nhãn. Chỉ có điều ông chưa biết viết gì lên nhãn. Đúng lúc ấy có thư của thị trưởng.

Thị trưởng sắp đi xa. "Tôi có ba chiếc mũ và hai hộp đựng mũ," ông viết. "Có bao nhiêu cách xếp? Xin trả lời bằng một chữ." Mọi người trong tháp đều ngồi tính, cả giáo sư Abel cũng tính, dù ông chỉ lên mượn cái kính viễn vọng. Thị trưởng nhận được bốn bức điện. Ông Fendrisk đánh điện "TÁM", Alice "bốn", Oliver cũng "bốn", còn giáo sư thì "hai".

![Hình 1. Bốn câu trả lời cho một câu hỏi. Mỗi hình nhỏ là một cách xếp.](figs/01-vi.svg)

::: {.verse}
**Ba chiếc mũ**

| Mũ thì ba, hộp thì hai,
| Bốn người cùng đếm, chẳng ai đếm nhầm.
| Hỏi sao để khỏi hiểu lầm,
| Giống hay khác phải để tâm từ đầu.
:::

## Bốn người cùng đúng

Không ai tính sai cả. Chỉ là mỗi người ngầm hiểu một kiểu, khi nào thì hai cách xếp được coi là một.

Với ông Fendrisk, mỗi chiếc mũ là một chiếc riêng, còn hộp thì có tên, "trái" và "phải". Chiếc mũ thứ nhất có hai hộp để vào, chiếc thứ hai cũng vậy, chiếc thứ ba cũng vậy, nên có $2\cdot2\cdot2=8$ cách.

Với Alice, mũ nào cũng là mũ. Nếu các mũ giống nhau thì chỉ còn thấy được mỗi hộp có mấy chiếc. Hộp trái có thể đựng 3, 2, 1 hoặc 0 chiếc, hộp phải đựng số còn lại. Thế là bốn cách.

Oliver phân biệt các mũ, nhưng không phân biệt các hộp, vì có ai nhìn một hộp mũ đóng kín mà gọi nó là hộp trái đâu? Nếu đổi tên hai hộp cho nhau, một cách trong tám cách của ông Fendrisk sẽ thành một cách khác, vì khi ấy chiếc mũ nào cũng nằm ở hộp kia. Vậy tám cách nằm thành từng chồng hai cách, và theo quy tắc chia ở mục 2.5 thì có $\frac82=4$ cách. Hoặc cả ba mũ ở chung, hoặc một trong ba chiếc nằm riêng.

Giáo sư thì không phân biệt gì hết. Với ông chỉ có "ba chiếc chung một hộp" và "hai chiếc một hộp, một chiếc hộp kia", ngoài ra không còn gì.

Như vậy có hai điều phải hỏi trước: các mũ khác nhau hay giống nhau, và các hộp có tên hay không có tên?

## Câu hỏi thứ ba

Thị trưởng lại viết thư. Ông bảo mũ của ông sẽ bẹp nếu hai chiếc phải chung một hộp. Mà xách một hộp rỗng ra sân ga thì trông cũng kỳ. Ông Fendrisk nhận ra ngay đây là câu hỏi thứ ba: mỗi hộp được đựng mấy chiếc mũ? Có ba câu trả lời hay gặp nhất. Hoặc bao nhiêu cũng được, hoặc nhiều nhất một, hoặc ít nhất một.

Câu đầu có hai đáp án, câu sau cũng hai, câu thứ ba có ba, vậy là $2\cdot2\cdot3=12$ trường hợp. Vừa đúng mỗi ngăn kéo một trường hợp.

| Mũ | Hộp | Bao nhiêu cũng được | Nhiều nhất một | Ít nhất một |
|---|---|---|---|---|
| khác nhau | có tên | 8 | 0 | 6 |
| giống nhau | có tên | 4 | 0 | 2 |
| khác nhau | không tên | 4 | 0 | 3 |
| giống nhau | không tên | 2 | 0 | 1 |

Đây là các con số cho ba mũ và hai hộp. Cột cuối tính được từ cột đầu, bằng cách bỏ đi những cách để một hộp rỗng. Khi hộp có tên thì có hai cách như thế, "tất cả bên trái" và "tất cả bên phải", nên $8-2=6$ và $4-2=2$. Khi hộp không tên thì chỉ có một, "tất cả ở chung", nên $4-1=3$ và $2-1=1$. Cột giữa toàn số 0, vì ba chiếc mũ không thể vào hai hộp mà chiếc nào cũng nằm riêng.

Với hai mũ và ba hộp thì cột giữa trông khá hơn. Nếu mũ khác nhau và hộp có tên, chiếc thứ nhất có 3 hộp, chiếc thứ hai còn 2 hộp, vậy là 6 cách. Nếu mũ giống nhau thì chỉ cần chọn hai trong ba hộp, có $\binom32=3$ cách. Nếu hộp không có tên thì trường hợp nào cũng chỉ có một cách: hai hộp có mũ, một hộp rỗng.

![Hình 2. Hai mũ trong ba hộp, mỗi hộp nhiều nhất một chiếc. Bốn trường hợp có 6, 3, 1 và 1 cách.](figs/02-vi.svg)

## Cái gì là mũ, cái gì là hộp?

Bây giờ ông Fendrisk lấy các câu hỏi của những ngày qua ra, lần lượt từng câu, và tìm ngăn kéo cho chúng. Muốn vậy phải biết cái gì đóng vai mũ và cái gì đóng vai hộp. Gọi $k$ là số đồ vật và $n$ là số hộp. Hôm đầu tiên Oliver đã cho mỗi loại trong sáu loại cờ được dùng lại bao nhiêu lần cũng được, và hỏi có bao nhiêu tín hiệu ba lá.

Lá cờ được treo vào một chỗ, Oliver nghĩ, vậy cờ là đồ vật, chỗ treo là hộp. Như thế ra $3^6=729$. Nhưng đếm như thế thì cả sáu lá đều phải lên cột, có lá phải treo chung chỗ, trong khi một tín hiệu chỉ có ba lá. Phải làm ngược lại mới đúng. Mỗi chỗ trong ba chỗ trên cột nhận đúng một lá cờ, còn một loại cờ có thể dùng cho nhiều chỗ. Vậy chỗ treo là đồ vật, loại cờ là hộp, và có $6^3=216$ tín hiệu.

![Hình 3. Bên trái, mỗi chỗ chọn một lá cờ, và đó là một tín hiệu. Bên phải, mỗi lá cờ chọn một chỗ, và đó là chuyện khác.](figs/03-vi.svg)

Có một cách để thử: **mỗi đồ vật vào đúng một hộp**, còn hộp thì có thể rỗng hoặc đựng nhiều đồ vật. Với đội chèo, đồ vật là bốn chỗ ngồi trên thuyền. Mỗi chỗ ngồi có đúng một người, còn mỗi người ngồi nhiều nhất một chỗ. Các chỗ ngồi coi như giống nhau, vì với một đội chèo thì không ai hỏi người nào ngồi đâu. Nhờ cách thử ấy, Oliver xếp đầy hết ngăn này đến ngăn khác.

| Câu hỏi | Đồ vật | Hộp | Trong mỗi hộp | Số cách |
|---|---|---|---|---|
| Tín hiệu, cờ được dùng lại (2.1) | 3 chỗ, khác nhau | 6 loại cờ | bao nhiêu cũng được | $n^k=6^3=216$ |
| Tín hiệu, mỗi lá một lần (2.1) | 3 chỗ, khác nhau | 6 lá cờ | nhiều nhất một | $n(n-1)(n-2)=120$ |
| Đội chèo (2.2) | 4 chỗ ngồi, giống nhau | 10 người | nhiều nhất một | $\binom nk=\binom{10}4=210$ |
| Bảy viên kẹo (2.3) | 7 viên kẹo, giống nhau | 3 đứa trẻ | bao nhiêu cũng được | $\binom{n+k-1}k=\binom97=36$ |
| Bảy viên kẹo, đứa nào cũng có (2.3) | 7 viên kẹo, giống nhau | 3 đứa trẻ | ít nhất một | $\binom{k-1}{n-1}=\binom62=15$ |

Trong cả năm câu, hộp đều có tên, vì người và cờ thì phân biệt được. Hai ngăn nữa cũng xong nhanh. Nếu hộp không có tên và mỗi hộp đựng nhiều nhất một đồ vật, thì $k$ hộp có đồ, các hộp còn lại rỗng, và mọi cách xếp trông như nhau. Vậy có 1 cách, hoặc 0 cách nếu số đồ vật lớn hơn số hộp. Ở đây đồ vật giống nhau hay khác nhau cũng không quan trọng.

Thế là đủ bảy ngăn. Từ BANANA và vòng đèn thì không tìm được ngăn nào, vì chúng đòi hỏi nhiều hơn ba câu trả lời kia. Ông Fendrisk đặt chúng lên nóc tủ.

## Năm mảnh giấy

Còn lại năm ngăn. Với những số nhỏ, ta có thể vẽ ra hết mà đếm, như đã làm với ba chiếc mũ. Nhưng chương này không có công thức cho năm ngăn ấy, nên ông Fendrisk đặt vào mỗi ngăn một mảnh giấy.

Có một điều đã thấy được ngay. Nếu mũ khác nhau và không hộp nào rỗng, thì có 6 cách khi hộp có tên và 3 cách khi hộp không tên. Đây lại là quy tắc chia: hai tên "trái" và "phải" gắn vào hai hộp có mũ theo $2!=2$ cách, và hai cách ấy khác nhau, vì trong hai hộp là những chiếc mũ khác nhau. Tương tự, với $n$ hộp thì mỗi chồng có $n!$ cách. Vì vậy ai tìm được công thức cho một trong hai ngăn này thì cũng có luôn công thức cho ngăn kia. Chương 5 sẽ lo ngăn hộp có tên, còn Chương 8 sẽ bỏ tên đi.

Giá lúc nào cũng chỉ cần chia là bỏ được tên thì hay biết mấy. Ta thử với hai mũ khác nhau và ba hộp, mỗi hộp bao nhiêu mũ cũng được. Khi hộp có tên, có $3\cdot3=9$ cách. Ba cái tên gắn được theo $3!=6$ cách, mà làm gì có chuyện $\frac96$ cách.

![Hình 4. Hai mũ khác nhau trong ba hộp có tên. Những cách chỉ khác nhau ở tên hộp nằm chung một chồng.](figs/04-vi.svg)

Các chồng không bằng nhau. Nếu hai mũ nằm riêng thì ba hộp khác hẳn nhau, một hộp có mũ thứ nhất, một hộp có mũ thứ hai, một hộp rỗng, và có 6 cách. Nếu hai mũ ở chung thì có hai hộp rỗng, trông y như nhau, và chỉ có 3 cách. Vậy có hai chồng, nghĩa là khi hộp không tên thì có 2 cách. Mũ giống nhau cũng gây rắc rối kiểu ấy. Nếu hai chiếc mũ giống nhau nằm riêng trong ba hộp, ta chỉ thấy được hộp nào rỗng, nên khi hộp có tên cũng chỉ có 3 cách chứ không phải 6.

Ba ngăn còn lại cũng thuộc về Chương 8. Như vậy cả bốn ngăn hộp không tên còn để ngỏ đều chờ ở đó, hai ngăn cho bao nhiêu cũng được và hai ngăn cho ít nhất một. Giữa chúng cũng có một mối liên hệ. Nếu mỗi hộp đựng bao nhiêu cũng được, thì số hộp dùng đến là một, hoặc hai, cứ thế cho tới $n$, và hộp nào dùng đến cũng có ít nhất một đồ vật. Vậy chỉ việc cộng lại. Với ba mũ khác nhau và hai hộp, ta được $1+3=4$, đúng là câu trả lời của Oliver.

![Hình 5. Chiếc tủ với mười hai nhãn. Bảy ngăn đã có quy tắc, năm ngăn còn lại có mảnh giấy ghi chương sẽ lấp đầy nó.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một câu hỏi có bốn câu trả lời đến chiếc tủ mười hai ngăn.](figs/06-vi.svg)

Ai hỏi một việc có bao nhiêu cách làm, ta hỏi lại ba câu. Các đồ vật có khác nhau không? Các hộp có tên không? Mỗi hộp được đựng mấy đồ vật? Rồi mới đếm.

Trong khi ấy thị trưởng phải ra cho kịp tàu. Ông không đợi được đợt điện báo thứ ba, nên đội luôn cả ba chiếc mũ, chiếc nọ chồng lên chiếc kia, và xách theo hai cái hộp rỗng. "KHÔNG CÓ TRONG BẢNG!" ông Fendrisk hét, khi nhìn thấy cảnh ấy qua kính viễn vọng.

Buổi tối, ông xem lại các nhãn một lần nữa. Đội chèo, kẹo, và kẹo mà đứa trẻ nào cũng có phần là ba câu hỏi khác nhau, vậy mà trên cả ba ngăn đều có cùng một ký hiệu, hai con số trong một cặp ngoặc tròn. $\binom62$ là 15, $\binom97$ là 36, $\binom{10}4$ là 210. Cho đến nay số nào cũng được tính riêng một mình. Có nơi nào tất cả những con số này ở chung với nhau không, và ở đó chúng có là hàng xóm của nhau không?

## Bí mật toán học

> **Mười hai trường hợp.** Xếp $k$ đồ vật vào $n$ hộp, mỗi đồ vật vào đúng một hộp. Đồ vật khác nhau hoặc giống nhau, hộp có tên hoặc không tên, và mỗi hộp đựng bao nhiêu đồ vật cũng được, hoặc nhiều nhất một, hoặc ít nhất một. Vậy có $2\cdot2\cdot3=12$ trường hợp. Với $k\ge1$ và $n\ge1$, ta đã giải được bảy.
>
> Đồ vật khác nhau, hộp có tên: $n^k$ cách nếu bao nhiêu cũng được, và $n(n-1)\cdots(n-k+1)$ cách nếu nhiều nhất một.
>
> Đồ vật giống nhau, hộp có tên: $\binom{n+k-1}k$ cách nếu bao nhiêu cũng được, $\binom nk$ cách nếu nhiều nhất một, và $\binom{k-1}{n-1}$ cách nếu ít nhất một.
>
> Hộp không tên, mỗi hộp nhiều nhất một đồ vật: 1 cách nếu $k\le n$, và 0 cách nếu $k>n$. Điều này đúng cả khi đồ vật khác nhau lẫn khi đồ vật giống nhau.

*Cách đọc các ký hiệu.* $k$ là số đồ vật, $n$ là số hộp. Trong chuyện mũ thì $k=3$ và $n=2$. Tích $n(n-1)\cdots(n-k+1)$ có $k$ thừa số, và bằng 0 nếu $k>n$.

*Vì sao đúng.* Công thức đầu tiên là quy tắc nhân, mỗi đồ vật chọn một hộp. Bốn công thức còn lại cho hộp có tên đã được chứng minh ở các mục 2.1, 2.2 và 2.3. Hai trường hợp cuối vừa giải thích ở trên. Năm trường hợp còn lại vẫn để ngỏ trong chương này: một trường hợp chờ Chương 5, bốn trường hợp chờ Chương 8.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khi nào hai cách được coi là một? | Bốn bức điện, bức nào cũng đúng | Hỏi cho rõ trước khi đếm |
| Ba câu hỏi | Mũ, hộp mũ, và mỗi hộp mấy chiếc | Tìm đúng trường hợp trong mười hai trường hợp |
| Đồ vật hay hộp | Mỗi chỗ trên cột nhận một lá cờ | Chọn giữa $6^3$ và $3^6$ |
| Bỏ tên hộp | Hai hộp rỗng trông y như nhau | Chỉ chia cho $n!$ được khi các chồng bằng nhau |
| Ngăn kéo còn để ngỏ | Năm mảnh giấy | Đánh dấu điều còn phải tìm |

## Thử nghĩ xem

1. Người đưa thư có tám tờ quảng cáo giống nhau cho ba ngôi nhà, nhà nào không có tờ nào cũng được. Đồ vật là gì, hộp là gì, đó là trường hợp nào, và có bao nhiêu cách phát?
2. Sáu đứa trẻ, mỗi đứa chọn một trong ba loại kem. Có bao nhiêu cách chọn? Người bán chỉ ghi mỗi loại bán được bao nhiêu, vậy có thể có bao nhiêu tờ ghi khác nhau?
3. Có bao nhiêu cách xếp ba chiếc mũ khác nhau vào ba hộp không tên, nếu mỗi hộp đựng bao nhiêu mũ cũng được?

::: {.answers}
**Lời giải.** 1. Tờ quảng cáo là đồ vật, và chúng giống nhau. Ngôi nhà là hộp có tên, và mỗi hộp bao nhiêu cũng được. Vậy có $\binom{3+8-1}8=\binom{10}8=45$ cách. 2. Đứa trẻ là đồ vật, vì mỗi đứa nhận đúng một loại kem, còn loại kem là hộp. Các đứa trẻ khác nhau, nên có $3^6=729$ cách chọn. Với người bán, các đứa trẻ giống nhau, nên có $\binom{3+6-1}6=\binom86=28$ tờ ghi khác nhau. 3. Cả ba ở chung: 1 cách. Hai chiếc ở chung, một chiếc nằm riêng: 3 cách, tùy chiếc nào nằm riêng. Mỗi chiếc một hộp: 1 cách. Tất cả là 5 cách.
:::

## Ghi chú lịch sử

**Mười hai cách đếm.** Vào những năm 1960, nhà toán học Gian-Carlo Rota xếp các bài toán đếm kiểu này, cùng với lời giải, vào một bảng có bốn dòng và ba cột. Joel Spencer đề nghị một cái tên cho bảng ấy, "The Twelvefold Way", lấy ý từ Bát chính đạo, con đường tám nhánh của đạo Phật. Richard Stanley, học trò của Rota, làm cho bảng được nhiều người biết đến. Về sau người ta thấy cần thêm ngăn kéo. Kenneth Bogart thêm hai dòng, hai cột nữa đến từ Chapel Hill, và năm 2007 Robert Proctor đưa ra một bảng có sáu dòng và năm cột. Thế là có ba mươi trường hợp.

*Nguồn: Robert A. Proctor, Let's Expand Rota's Twelvefold Way for Counting Partitions!, 2007, arXiv math/0606404.*
