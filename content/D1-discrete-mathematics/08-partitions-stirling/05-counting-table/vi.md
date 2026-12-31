---
title: Những ngăn kéo cuối cùng
form: 2
quote: "Bao nhiêu năm người ta gọi tôi là ngăn trống. Tôi thì bảo mình đang đợi đúng câu hỏi."
by: "Ngăn kéo dưới cùng bên trái"
---

"Xếp bốn chiếc bánh vào ba cái túi thì có mười ba cách rưỡi," Oliver nói, và bà lái đò bảo cậu cho bà xem cái nửa cách ấy.

Cái tủ của Phòng cờ hiệu đứng trên cầu tàu. Đó là cái tủ của chương 2, có bốn hàng, mỗi hàng ba ngăn kéo, mỗi ngăn dành cho một loại câu hỏi đếm. Tám ngăn đã có quy tắc. Bốn ngăn kia mang chữ *Trống*, và bên trong chỉ có những mẩu giấy ghi các câu hỏi chưa ai trả lời được. Mẩu đầu tiên hỏi: *bốn chiếc bánh khác nhau, ba cái túi giống hệt nhau, và túi được phép trống*. Oliver biết ngay phải làm gì. Nếu các túi có tên thì có $3^4=81$ cách, vì mỗi chiếc bánh có thể vào một trong ba túi. Bỏ tên đi, cậu nói, thì cứ sáu cách lại là một, vì có sáu cách đặt ba cái tên cho ba cái túi. Mà $81/6=13{,}5$.

Cậu lấy bốn chiếc bánh và ba cái túi, rồi tìm cái nửa cách cho đến khi bánh nguội ngắt. Con số sáu sai ở chỗ nào?

## Ba câu hỏi, mười hai ngăn

Trước hết hãy xem cái tủ được đóng ra sao. Những vật đem xếp ta gọi là "bi", những chỗ chứa ta gọi là "hộp". Khi đó có ba câu hỏi. Các viên bi có tên, hay giống hệt nhau? Các hộp có tên, hay giống hệt nhau? Và một hộp được chứa mấy viên bi: bao nhiêu cũng được, nhiều nhất một, hay ít nhất một? Vậy có $2\cdot2\cdot3=12$ trường hợp, và cả bảng gọi là **mười hai cách đếm** (tiếng Anh: the Twelvefold Way).

Với bốn viên bi và ba cái hộp, cái tủ lúc ấy như thế này.

| Cái gì có tên? | Bao nhiêu cũng được | Nhiều nhất một | Ít nhất một |
|---|---:|---:|---:|
| bi và hộp | 81 | 0 | 36 |
| chỉ hộp | 15 | 0 | 3 |
| chỉ bi | ? | 0 | ? |
| không gì cả | ? | 0 | ? |

![Hình 1. Cái tủ của Phòng cờ hiệu. Bốn ngăn chỉ có dấu hỏi.](figs/01-vi.svg)

Số $36$ là của chương 5, nhờ bớt đi những cách có hộp trống rồi trả lại một ít. Các số $15$ và $3$ là của chương 2, nơi kẹo xếp thành một dãy, và những que diêm cho biết phần của mỗi đứa trẻ hết ở đâu. Cột giữa toàn số 0, vì bốn viên bi không thể nằm mỗi viên một hộp trong ba hộp. Còn bốn ngăn trống đều thuộc về những cái hộp không tên.

## Nửa cách từ đâu mà ra

Alice lấy một trong $81$ cách: cả bốn chiếc bánh ở trong túi mang tên A, còn túi B và túi C trống. Bây giờ cô cho các tên đổi chỗ. Nếu B và C đổi tên cho nhau thì chẳng có gì xảy ra, vì túi trống nào cũng như nhau. Cách này chỉ có ba bản chép, không phải sáu.

Nếu hai túi có bánh thì túi thứ ba là túi trống, và cả sáu thứ tự của các tên cho sáu cách khác nhau. Nếu ba túi đều có bánh thì cũng là sáu. Vậy không được chia tất cả cho cùng một số. Phải phân loại trước đã.

| Số túi có bánh | Số cách khi túi không tên | Mỗi cách có mấy bản | Số cách khi túi có tên |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 3 |
| 2 | 7 | 6 | 42 |
| 3 | 6 | 6 | 36 |

Cột bên phải cộng lại được $81$, vừa khớp. Còn các số $1$, $7$ và $6$ từ đâu ra? Bà lái đò nhận ra trước tiên, vì bốn chiếc bánh trong những túi giống hệt nhau cũng là bốn người khách trên những chiếc thuyền giống hệt nhau. Túi có bánh là thuyền, còn túi trống ở lại bến. Vậy đó là các số $S(4,1)$, $S(4,2)$ và $S(4,3)$ của 8.1, và ngăn trống nhận được $1+7+6=14$.

![Hình 2. Trả lại tên cho các túi: một túi có bánh thì chỉ ra ba bản, hai túi có bánh thì ra sáu. Các chữ số là số hiệu của những chiếc bánh.](figs/02-vi.svg)

Ngăn tiếp theo cũng hỏi về mấy chiếc bánh ấy, nhưng không túi nào được trống. Khi đó chỉ còn hàng cuối của bảng, tức là $S(4,3)=6$. Ở đây phép chia của Oliver đúng ngay từ đầu: $36/6=6$. Được chia cho sáu khi cả sáu thứ tự của các tên đều phân biệt được. Ở đây thì được, vì không túi nào trống và các chiếc bánh đều khác nhau.

::: {.verse}
**Nửa cách**

| Tám mươi mốt, sáu đem chia,
| Cậu ra nửa cách. Nửa kia đâu rồi?
| Bánh dồn một túi, thế thôi,
| Còn hai túi rỗng cứ ngồi ngó nhau.
| Đổi tên, nào khác trước sau,
| Chỉ ra ba bản, lấy đâu sáu lần.
| Xếp riêng từng loại, đếm dần,
| Loại nào chia nấy, khỏi phân vân gì.
:::

## Khi chẳng thứ gì có tên

Còn lại hai ngăn. Bây giờ cả những chiếc bánh cũng giống hệt nhau. Ta chỉ còn nói được mỗi túi có mấy chiếc, và các túi đứng theo thứ tự nào thì không quan trọng. Đó là một đống bốn thùng có nhiều nhất ba hàng, như ở 8.4: $4$, $3+1$, $2+2$ và $2+1+1$. Vậy ngăn thứ ba nhận số $4$. Ngăn cuối cùng, nơi túi nào cũng phải có bánh, nhận số $1$, vì chỉ $2+1+1$ có ba hàng.

Lấy $15$ cách khi túi có tên mà chia thì có ra không? Không, $15/6$ cũng chẳng phải số nguyên, và lần này không chỉ tại những túi trống. Trong $2+1+1$ không túi nào trống mà vẫn chỉ có ba bản, vì hai túi đựng một chiếc bánh trông giống hệt nhau.

| Đống | Các cách khi túi có tên | Bao nhiêu |
|---|---|---:|
| $4$ | túi có bánh là A, B hoặc C | 3 |
| $3+1$ | A, B hoặc C nhận ba chiếc, rồi một trong hai túi kia nhận chiếc lẻ | 6 |
| $2+2$ | túi trống là A, B hoặc C | 3 |
| $2+1+1$ | túi có hai chiếc là A, B hoặc C | 3 |

![Hình 3. Bốn đống bánh, và mười lăm cách mở ra từ đó khi các túi có tên.](figs/03-vi.svg)

Tất cả là $3+6+3+3=15$. Các đống có số bản chép khác nhau, nên đem tất cả chia cho cùng một số thì không thể từ $15$ ra $4$.

## Cái tủ đã đầy

Bây giờ mỗi ngăn có thể nhận một quy tắc thay cho một con số. Chú ý, hai chữ đổi vai cho nhau: ở 8.1 và 8.4 có $n$ người hoặc $n$ thùng, và $k$ thuyền hoặc $k$ hàng. Trên cái tủ, như ở chương 2, có $k$ viên bi và $n$ cái hộp, mỗi thứ ít nhất một. Vậy ở đây $S(k,n)$ đếm các cách chia $k$ người vào $n$ chiếc thuyền, còn $p_n(k)$ đếm các đống có $k$ thùng xếp thành $n$ hàng.

| Cái gì có tên? | Bao nhiêu cũng được | Nhiều nhất một | Ít nhất một |
|---|---|---|---|
| bi và hộp | $n^k$ | $n(n-1)\cdots(n-k+1)$ | $n!\,S(k,n)$ |
| chỉ hộp | $\binom{n+k-1}{k}$ | $\binom nk$ | $\binom{k-1}{n-1}$ |
| chỉ bi | $S(k,1)+\dots+S(k,n)$ | 1 hoặc 0 | $S(k,n)$ |
| không gì cả | $p_1(k)+\dots+p_n(k)$ | 1 hoặc 0 | $p_n(k)$ |

*Hàng thứ nhất.* Mỗi viên bi có $n$ hộp để chọn. Nếu mỗi hộp chỉ nhận một viên thì viên sau có ít hơn viên trước một hộp để chọn. Nếu không hộp nào được trống thì $n!\,S(k,n)$ thay cho cái tổng dài của chương 5: trước hết chia bi thành $n$ nhóm, sau đó đặt tên hộp cho các nhóm.

*Hàng thứ hai.* Xếp $k$ viên bi thành một dãy, rồi đặt $n-1$ que diêm để ngăn các hộp. Trong $n+k-1$ chỗ ấy, ta chọn $k$ chỗ cho bi. Nếu mỗi hộp chỉ nhận một viên thì ta chọn $k$ hộp có bi. Nếu không hộp nào được trống thì $n-1$ que diêm phải nằm ở những khe khác nhau, mà giữa $k$ viên bi có $k-1$ khe.

*Hai hàng dưới.* Đó là những chiếc thuyền và những đống thùng. "1 hoặc 0" nghĩa là $1$ nếu đủ hộp, $k\le n$, còn không thì là $0$: khi mỗi viên bi nằm riêng một hộp và các hộp giống hệt nhau thì chẳng có gì để chọn.

![Hình 4. Cái tủ đã đầy, với bốn viên bi và ba cái hộp.](figs/04-vi.svg)

Nếu có người mang thêm túi đến, và mỗi túi đựng bao nhiêu bánh cũng được, thì sao? Túi có tên thì con số cứ lớn mãi. Túi không tên thì nó dừng lại.

| Số túi cho bốn chiếc bánh | 1 | 2 | 3 | 4 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| bánh khác nhau, túi giống nhau | 1 | 8 | 14 | 15 | 15 | 15 |
| bánh giống nhau, túi giống nhau | 1 | 3 | 4 | 5 | 5 | 5 |

Bốn chiếc bánh không thể nằm trong nhiều hơn bốn túi, và thêm một túi trống thì chẳng đổi được gì. Vậy từ bốn túi trở đi, ta có số Bell $B_4=15$ của bài hát bốn câu, còn $5$ là số tất cả các phân hoạch của số $4$.

## Những mẩu giấy ngoài phố

Người ta không đến hỏi về bi và hộp. Người ta mang đồ đạc ra bến. Cái khó là tìm đúng ngăn, và ba câu hỏi giúp ta tìm.

*Bác hàng sách xếp sáu cuốn sách khác nhau vào ba thùng giống hệt nhau, thùng được phép trống.* Sách có tên, thùng không có tên, bao nhiêu cũng được. Quy tắc là $S(6,1)+S(6,2)+S(6,3)=1+31+90=122$. Nếu đem chia thì được $729/6=121{,}5$.

*Đó là sáu bản của cùng một cuốn sách, và không thùng nào được trống.* Chẳng gì có tên, ít nhất một: $p_3(6)=3$, cụ thể là $4+1+1$, $3+2+1$ và $2+2+2$.

*Sáu bản ấy chia cho ba đứa trẻ, có thể có đứa không được cuốn nào.* Trẻ con thì có tên. Đó là hàng thứ hai: $\binom82=28$.

*Sáu câu hát gieo đúng ba vần thì có mấy cách gieo?* Các câu khác nhau, vần chỉ là nhóm, và không nhóm nào trống: $S(6,3)=90$.

![Hình 5. Ba câu hỏi dẫn đến đúng ngăn. Các dấu nghĩa là bao nhiêu cũng được (≥ 0), nhiều nhất một (≤ 1) và ít nhất một (≥ 1). Lối đi của bác hàng sách vẽ màu cam.](figs/05-vi.svg)

Không phải cái gì cũng vào được tủ. Nếu một thùng chỉ chứa được nhiều nhất hai cuốn, hoặc trong sáu cuốn có hai cuốn giống nhau còn những cuốn khác thì không, thì cả mười hai ngăn đều không hợp. Các vòng múa ở 8.3 cũng không có trong tủ: trong vòng múa thì ai đứng ngay sau ai là quan trọng, còn trong hộp thì không. Nhưng phân loại theo số bản chép, và hỏi viên bi cuối cùng, thì vẫn có ích.

## Con đường đã đi

![Hình 6. Con đường của cả chương.](figs/06-vi.svg)

Hầu hết các truyện trong chương này đều xếp bi vào hộp. Hành khách, câu hát, thùng và bánh là bi. Thuyền, vần, hàng và túi là hộp.

::: {.verse}
**Mười hai ngăn kéo**

| Bi kia có được đặt tên?
| Hộp kia có chữ, hay quên mất rồi?
| Bao nhiêu cũng được, một thôi,
| Hay là chẳng hộp nào ngồi trống không?
| Ba câu hỏi đáp vừa xong,
| Mười hai ngăn kéo đứng trong tủ này.
| Bốn ngăn để trống bao ngày,
| Hôm nay quy tắc xếp đầy bên trong.
:::

Bà lái đò tự tay chèo cái tủ sang bên kia cảng. Chẳng còn ngăn nào trống, mà bất cứ thứ gì rời bến của bà, bà cũng chỉ đòi có thế. Alice giữ lại một bản chép các quy tắc, còn Oliver giữ bốn chiếc bánh nguội, ba cái túi, tám tấm thẻ và một nắm đồng xu. Với những thứ ấy trên bàn bếp thì tìm ra được gì?

## Bí mật toán học

> **Mười hai cách đếm.** $k$ viên bi được xếp vào $n$ cái hộp, $k,n\ge1$. Bi có tên hoặc giống hệt nhau, hộp có tên hoặc giống hệt nhau, và mỗi hộp chứa bao nhiêu bi cũng được, nhiều nhất một viên, hoặc ít nhất một viên. Số cách xếp là
>
> - bi và hộp đều có tên: $n^k$, $\;n(n-1)\cdots(n-k+1)$, $\;n!\,S(k,n)$;
> - chỉ hộp có tên: $\binom{n+k-1}{k}$, $\;\binom nk$, $\;\binom{k-1}{n-1}$;
> - chỉ bi có tên: $S(k,1)+\dots+S(k,n)$, $\;1$ hoặc $0$, $\;S(k,n)$;
> - không gì có tên: $p_1(k)+\dots+p_n(k)$, $\;1$ hoặc $0$, $\;p_n(k)$.
>
> Chỗ ghi "$1$ hoặc $0$" là $1$ khi $k\le n$ và là $0$ khi $k>n$.
>
> **Nhiều hộp.** Với $n\ge k$, số đầu tiên ở hàng thứ ba là số Bell $B_k$, và số đầu tiên ở hàng thứ tư là số tất cả các phân hoạch của số $k$.
>
> **Phép chia.** Được chia cho $n!$ để bỏ tên của các hộp nếu cả $n!$ thứ tự của các tên cho những cách khác nhau. Khi bi có tên, điều này đúng nếu không hộp nào trống.

Ở mỗi hàng, ba chỗ ứng với bao nhiêu cũng được, nhiều nhất một, ít nhất một. $S(k,n)$ là số phân hoạch của một tập hợp $k$ phần tử thành $n$ khối, còn $p_n(k)$ là số phân hoạch của số $k$ thành $n$ phần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ba câu hỏi | Cái tủ mười hai ngăn kéo | Tìm quy tắc trước khi tính |
| Bản chép | Hai túi trống đổi tên mà chẳng ai thấy | Biết khi nào được chia |
| Bi có tên, hộp không tên | Khách ngồi trên thuyền | Dùng $S(k,n)$ |
| Chẳng thứ gì có tên | Thùng xếp thành hàng | Dùng $p_n(k)$ |
| Hộp nhiều hơn bi | Thêm một túi trống | Đi đến $B_k$ |
| $n!\,S(k,n)$ | Chia nhóm trước, đặt tên sau | Đếm khi không hộp nào được trống |

## Thử nghĩ xem

1. Năm cuốn sách khác nhau xếp vào hai thùng giống hệt nhau, một thùng được phép trống. Oliver lấy $2^5=32$ chia cho $2$ và được $16$. Có đúng không, và vì sao ở đây lại chia được?
2. Bảy đồng xu giống hệt nhau bỏ vào ba cái túi giống hệt nhau. Túi được phép trống. Có bao nhiêu cách?
3. Bảy viên kẹo giống hệt nhau chia cho ba đứa trẻ, đứa nào cũng được ít nhất một viên. Đó là ngăn nào, và có bao nhiêu cách?

::: {.answers}
**Lời giải.** 1. Đúng. $S(5,1)+S(5,2)=1+15=16$. Với hai thùng thì nhiều nhất một thùng trống, và nó khác hẳn thùng có sách. Vì vậy mỗi cách có đúng hai bản chép. Với ba thùng thì có thể có hai thùng trống, và khi đó phép chia hỏng. 2. $p_1(7)+p_2(7)+p_3(7)=1+3+4=8$. 3. Chỉ trẻ con có tên, và ít nhất một: $\binom62=15$.
:::

## Ghi chú lịch sử

**Bốn hàng và ba cột.** Trong những năm 1960, Gian-Carlo Rota nhận thấy nhiều bài toán đếm trong sách và trong các bài giảng cùng nằm trong một cái bảng có bốn hàng và ba cột. Joel Spencer đề nghị cái tên "The Twelvefold Way", vì ông nghĩ đến Bát chánh đạo của đạo Phật. Richard Stanley làm cho cái bảng được nhiều người biết nhờ cuốn giáo trình của mình. Từ đó người khác đã nối thêm, vì ta có thể hỏi nhiều hơn ba câu. Robert Proctor lập một bảng ba mươi trường hợp, trong đó chẳng hạn thứ tự bên trong một hộp cũng có thể được tính.

*Nguồn: Robert A. Proctor, "Let's Expand Rota's Twelvefold Way for Counting Partitions!", 2006, arXiv:math/0606404.*

**Giáo sư của hai môn.** Gian-Carlo Rota sinh năm 1932 ở Vigevano, nước Ý. Cha ông bị các đội tử thần của Mussolini lùng bắt, và cả nhà phải trốn qua núi sang Thụy Sĩ, về sau đến Ecuador. Ở Hoa Kỳ, ông trở thành giáo sư tại Viện Công nghệ Massachusetts. Ở đó ông dạy toán và dạy cả triết học, và cho đến nay chỉ mình ông từng mang chức danh "giáo sư toán ứng dụng và triết học" tại viện này.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gian-Carlo Rota", MacTutor History of Mathematics Archive.*
