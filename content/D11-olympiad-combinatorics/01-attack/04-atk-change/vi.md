---
title: Đếm tới năm mươi
form: 2
quote: "Tôi từng đứng ở bốn mươi chín. Ở đó vắng lắm."
by: "Một người đã thua"
---

Alice nói bốn, và thế là cô bé đã thua, nhưng phải mười phút sau cô mới biết. Ngồi bên kia chiếc bàn nhỏ là ông Talbrisk, ông vừa cất chiếc mũ to xuống gầm ghế để cái mũ khỏi nghe lỏm. Tấm thẻ nằm giữa hai người ghi luật chơi.

*Hai người cùng đếm lên. Họ bắt đầu từ 0 và thay phiên nhau. Mỗi lượt, người chơi cộng vào số vừa nói một số nguyên, ít nhất là 1 và nhiều nhất là 6, rồi đọc kết quả. Không ai được bỏ lượt. Ai nói 50 thì thắng. Khách đi trước.*

Ông Talbrisk nói tám. Alice nói mười bốn, ông nói mười lăm. Cứ thế mãi, tới cuối cùng cô đứng ở bốn mươi chín, từ đó chỉ còn một số để nói, mà lại tới lượt ông nói số ấy. "Năm mươi!" ông hô to, và tới tiếng hô thứ ba thì mấy người ngoài cửa đã ngoái cả lại.

![Hình 1. Chiếc bàn, hai cái ghế và các số từ 0 đến 50. Ở lượt đầu, Alice được nói 1, 2, 3, 4, 5 hoặc 6.](figs/01-vi.svg)

Bạn hãy rủ một người trong nhà chơi vài ván. Trò này không cần đồ gì, đến cái bàn cũng không cần. Khách có cách nào chắc chắn thắng không, hay chủ nhà mới có? Và lượt đầu thì nên nói số mấy?

## Nhìn từ đầu

Oliver muốn biết cho chính xác. Lượt đầu Alice có sáu số để nói. Với mỗi số lại có sáu cách đáp, vậy là có $6\cdot6=36$ cách mở đầu. Sau ba lượt thì có $216$. Cậu lấy bút chì thật nhọn vẽ tất cả thành một cái cây ở mặt sau tờ áp phích, và sau ba lượt thì tờ giấy kín chỗ. Mà một ván như thế dài ít nhất chín lượt, vì tám bước sáu mới tới bốn mươi tám. Sau mười lượt sẽ có

$$6^{10}=60\,466\,176$$

con đường. Tệ nhất là cái cây chẳng giúp được gì. Không nhánh nào cho cậu biết nó tốt hay xấu, vì lúc mở đầu thì chuyện gì cũng còn có thể xảy ra.

![Hình 2. Cái cây của Oliver sau ba lượt: 6, rồi 36, rồi 216 ngọn. Cạnh các nhánh đầu là số đầu tiên Alice nói.](figs/02-vi.svg)

Cậu ghim tờ áp phích lên tường. Mẩu giấy bên cạnh ghi: "Các nhánh đều đúng, nhưng đứng ở nhánh nào tớ cũng không thấy được đoạn cuối."

## Nhìn từ cuối

Alice đọc mẩu giấy ấy hai lần. Đứng đây không thấy đoạn cuối, vậy thì ta đi tới đó mà đứng.

Ta nghĩ về mấy lượt cuối cùng. Ai nói $50$ là thắng. Khi nào tôi nói được số ấy? Khi người kia vừa nói $44$, $45$, $46$, $47$, $48$ hoặc $49$, vì lúc đó chỉ còn thiếu nhiều nhất là sáu. Còn khi nào người kia buộc phải nói một trong các số đó, không còn lựa chọn nào khác? Khi tôi đã nói $43$. Từ $43$ chỉ tới được các số từ $44$ đến $49$.

![Hình 3. Từ 43, bước nào cũng dừng trong khoảng từ 44 đến 49, và từ mỗi số ấy đều nói được 50.](figs/03-vi.svg)

Vậy ai nói $43$ thì cầm chắc $50$. Bây giờ hãy quên năm mươi đi một lát. Hai người đang chơi "đếm tới bốn mươi ba", và đó vẫn là trò cũ với một số nhỏ hơn. Cũng vì lẽ ấy, trước đó ta muốn nói $36$, trước nữa là $29$. Mỗi lần lùi lại bảy:

$$50,\ 43,\ 36,\ 29,\ 22,\ 15,\ 8,\ 1 .$$

Tới $1$ thì hết chỗ lùi. Mà $1$ lại là một số nói được ngay ở lượt đầu!

![Hình 4. Tám số mà ta muốn nói, kể từ cuối về đầu.](figs/04-vi.svg)

::: {.verse}
**Xuống thang trước đã**

| Năm mươi đứng tít trên cao,
| Muốn lên, hãy hỏi bậc nào kề bên.
| Lùi đi bảy bậc, lùi thêm,
| Bảy rồi lại bảy, xuống thềm thấp hơn.
| Đến khi chạm một, dừng chân,
| Quay đầu mà đếm, lên dần năm mươi.
| Bạn thêm mấy bước tùy người,
| Tớ thêm cho đủ bảy, cười mà đi.
:::

Nhìn từ cuối thì tìm ra kế hoạch, còn bây giờ ta kể được kế hoạch ấy từ đầu. Alice nói $1$. Ông Talbrisk cộng thêm $a$ thì cô cộng thêm $7-a$. Lúc nào làm thế cũng đúng luật, vì khi $a$ nằm từ $1$ đến $6$ thì $7-a$ cũng nằm từ $1$ đến $6$. Hai người cộng lại đã tiến bảy bước, nên cô lần lượt nói $8$, $15$, $22$, $29$, $36$, $43$ và $50$, mặc cho ông làm gì.

Một kế hoạch như thế, có sẵn câu đáp cho mọi nước đi của người kia, gọi là **chiến lược thắng**. Ở đây ta còn có hẳn công thức để làm theo. Nửa còn lại cũng phải kể: nếu khách mở đầu bằng một số từ $2$ đến $6$ thì chủ nhà nói được $8$, và từ đó tất cả các số kia là của *ông*. Chỉ có số $1$ là thắng.

Hai người chơi ván nữa.

| Lượt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Alice nói | 1 | 8 | 15 | 22 | 29 | 36 | 43 | 50 |
| Ông Talbrisk nói | 4 | 13 | 21 | 24 | 30 | 40 | 48 | |

Tới $30$, ông ngẩng nhìn trần nhà một lúc lâu. Tới $48$ thì ông bật cười, và khi Alice nói năm mươi, ông hô hộ cô ba lần liền. Bao nhiêu năm nay ông vẫn nhường khách đi trước, mà lần nào đó cũng là chỗ tốt hơn. Chỉ có điều hiếm ai ngồi vào đó cho đúng cách.

## Những ngọn đèn cạnh nhau

Phía trên ô cửa kế tiếp treo năm ngọn đèn nhỏ thành một hàng. Mỗi ngọn có thể sáng hoặc tắt, và tấm thẻ hỏi: *Trong tất cả các kiểu sáng của năm ngọn đèn, có bao nhiêu kiểu có hai đèn sáng cạnh nhau, ở ít nhất một chỗ?*

Thêm mỗi ngọn đèn thì số kiểu tăng gấp đôi, nên có $2^5=32$ kiểu. Oliver bắt tay vào ngay. Hai đèn sáng cạnh nhau có thể ở chỗ một và hai, hoặc hai và ba, hoặc ba và bốn, hoặc bốn và năm. Chọn xong hai đèn đó thì ba đèn kia tùy ý, mỗi lần được $8$ kiểu. Vậy $8+8+8+8=32$.

Nhưng như thế là tất cả các kiểu, trong đó có cả kiểu năm đèn đều tắt! Có những kiểu đã được cậu đếm hơn một lần. Kiểu năm đèn cùng sáng gặp cậu tới bốn lần. Chỗ này sửa được, nhưng phải kiên nhẫn và tốn nhiều giấy.

![Hình 5. Mỗi vòng cung nối hai đèn sáng cạnh nhau. Kiểu năm đèn cùng sáng có bốn vòng cung nên bị đếm bốn lần.](figs/05-vi.svg)

Với tấm thẻ này, Alice làm như với tấm thẻ trước: cô nhìn từ phía bên kia. Cô đếm những kiểu mà thẻ *không* hỏi, tức là những kiểu không có hai đèn sáng nào cạnh nhau. Một kiểu lặng lẽ như vậy kết thúc theo một trong hai cách. Hoặc đèn cuối tắt, và phía trước là một kiểu lặng lẽ bất kỳ ngắn hơn một đèn. Hoặc đèn cuối sáng. Khi đó đèn ngay trước phải tắt, và phía trước hai đèn này là một kiểu lặng lẽ bất kỳ ngắn hơn hai đèn.

Vậy với mỗi độ dài, ta cộng hai số đứng trước. Một đèn thì cả hai kiểu đều lặng lẽ, hai đèn thì được ba trong bốn kiểu:

| Số đèn | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Kiểu lặng lẽ | 2 | 3 | 5 | 8 | 13 |

![Hình 6. Mười ba kiểu lặng lẽ của năm ngọn đèn. Tám kiểu bên trái có đèn cuối tắt, năm kiểu bên phải có đèn cuối sáng.](figs/06-vi.svg)

Mười ba kiểu lặng lẽ, vậy $32-13=19$ kiểu có hai đèn sáng cạnh nhau. Phần còn lại sau khi lấy những thứ cần đếm ra khỏi tất cả gọi là **phần bù**. Có khi đếm phần bù dễ hơn đếm chính thứ được hỏi, nhất là khi câu hỏi có chữ "ít nhất một". Điều ngược lại khi ấy chỉ đơn giản là "không có".

::: {.verse}
**Những kiểu lặng lẽ**

| Đèn kề đèn nhiều quá,
| Một kiểu đếm mấy lần.
| Hãy đếm kiểu lặng lẽ,
| Đèn sáng chẳng ai gần.
|
| Mười ba kiểu như thế,
| Ba mươi hai bớt đi,
| Mười chín kiểu còn lại
| Có hai đèn thầm thì.
:::

## Bốn cách đổi một tấm thẻ

Alice đã lật hai tấm thẻ, và lần nào câu hỏi mới cũng dễ hơn câu cũ. Còn có những cách đổi khác thuộc loại này, trong đó hai cách ta đã gặp mà chưa gọi tên.

| Cách đổi | Trông ra sao | Một ví dụ |
|---|---|---|
| Bắt đầu từ cuối | Hỏi xem ngay trước đích là gì | $50$, rồi $43$, rồi $36$ |
| Đếm điều ngược lại | Tất cả, trừ đi những thứ không được hỏi | $32-13=19$ |
| Nói bằng ngôn ngữ khác | Vẫn điều ấy, dưới một cái tên đã quen | Vì sao $10\cdot9\cdot8\cdot7$ chia hết cho $24$? Vì kết quả đếm một thứ có thật: số cách chọn bốn cái chốt trong mười cái, như ở Mục 1.2 |
| Thêm hoặc bớt một điều kiện | Xem một câu trên thẻ dùng để làm gì | Cho phép ba dây cùng đi qua một điểm: khi đó sáu chốt có thể chỉ cho $30$ phần chứ không phải $31$ |

Ta nhận ra những tấm thẻ như vậy khi thấy mình đang đứng nhầm phía. Ở đầu thì chuyện gì cũng có thể, còn ở cuối chỉ còn lại ít khả năng. Hoặc những thứ cần đếm chồng lên nhau đủ kiểu, còn những thứ không cần thì dễ tả.

Không phải lúc nào cách này cũng giúp được. Giả sử hai người cứ đếm lên, và khi chuông reo, ai vừa nói xong thì thắng. Không ai biết bao giờ chuông reo. Vậy là không có số cuối, không có số ngay trước số cuối, không có đoạn cuối nào để tới mà đứng. Còn đếm điều ngược lại thì chỉ mất công, nếu điều ngược lại cũng rối như thế.

## Con đường đã đi

![Hình 7. Hai lần nhìn từ phía bên kia.](figs/07-vi.svg)

Sau ô cửa cuối cùng có tiếng ầm ì, như ai đang lăn một cái thùng trên ván cầu tàu. Đó là một quyển sách. Sách dựng đứng, dày một mét, và theo sau là bác đưa thư ôm tập thứ hai. "Còn nữa đấy," bác nói. Một cái kệ dài hai mét đã chờ sẵn. Nhưng một dãy sách cứ dài thêm mãi thì nhìn đâu ra đoạn cuối. Ta làm gì với một bài toán không có phía bên kia?

## Bí mật toán học

> **Đổi bài toán:** khi một câu hỏi không chịu mở ra, hãy đổi nó thành câu hỏi khác mà lời giải đưa ta trở về câu hỏi đầu.
>
> **Đi ngược từ cuối:** hai người bắt đầu từ $0$ và thay phiên cộng thêm một số nguyên từ $1$ đến $k$. Ai nói $N$ thì thắng. Ta muốn nói $N$, $N-(k+1)$, $N-2(k+1)$, và cứ thế lùi mãi; người kia cộng $a$ thì ta đáp bằng $k+1-a$. Nếu một trong các số ấy nằm từ $1$ đến $k$ thì người đi trước nói số đó và thắng. Nếu trong các số ấy có $0$ thì người đi sau thắng.
>
> **Phần bù:** số thứ cần đếm bằng số tất cả trừ đi số thứ không cần đếm.
>
> **Hàng đèn:** nếu có $q(n)$ kiểu sáng của $n$ đèn không có hai đèn sáng cạnh nhau thì $q(1)=2$, $q(2)=3$ và $q(n)=q(n-1)+q(n-2)$ với $n\ge3$. Vậy có $2^n-q(n)$ kiểu có hai đèn sáng cạnh nhau.

Trong trò đếm tới năm mươi, $N=50$ và $k=6$, nên mỗi lần lùi $k+1=7$. Hãy đọc $q(n-1)+q(n-2)$ là "đèn cuối tắt, hoặc đèn cuối sáng và đèn ngay trước tắt". Các số $2,3,5,8,13$ thuộc dãy **số Fibonacci**, trong đó mỗi số là tổng của hai số đứng trước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đi ngược từ cuối | Đứng ở 50 mà nhìn xuống 43 | Khi đoạn cuối đơn giản hơn đoạn đầu |
| Câu đáp $7-a$ | Hai bước lúc nào cũng gộp thành bảy | Biến các số thành một kế hoạch đáp được mọi nước đi |
| Phần bù | Mười ba kiểu lặng lẽ | Khi "ít nhất một" xảy ra theo nhiều cách |
| Đếm trùng | Năm đèn cùng sáng, gặp tới bốn lần | Nhận ra một tổng quá lớn |
| Ngôn ngữ khác | Một phân số biết đếm chốt | Dùng điều mình đã biết |
| Không có số cuối | Cái chuông thích reo lúc nào thì reo | Nhận ra khi lối đi từ cuối bị chặn |

## Thử nghĩ xem

1. Ở ván đầu, Alice nói mười bốn. Giả sử lúc ấy ông Talbrisk lơ đãng mà nói mười chín. Cô nên nói số mấy?
2. Hai người đếm tới $49$ với luật cũ. Bây giờ ai chắc chắn thắng được, và bằng cách nào?
3. Sáu ngọn đèn treo thành một hàng. Có bao nhiêu kiểu có hai đèn sáng cạnh nhau?

::: {.answers}
**Lời giải.** 1. Từ $19$ nói được các số từ $20$ đến $25$, trong đó có $22$. Vậy cô nói $22$, và từ đó các số tốt là của cô. Người kia sai lúc nào thì lối đi mở ra lúc ấy. 2. Bây giờ các số tốt là $49, 42, 35, 28, 21, 14, 7$ và $0$. Số $0$ đã có sẵn khi ván chơi bắt đầu, nên người đi trước ở chỗ kém hơn. Người đi sau cứ đáp $a$ bằng $7-a$. 3. Trong $2^6=64$ kiểu có $8+13=21$ kiểu lặng lẽ, nên có $64-21=43$ kiểu.
:::

## Ghi chú lịch sử

**Một trò chơi từ năm 1612.** Trò đếm lên này đã cũ lắm. Claude Gaspard Bachet đưa trò ấy vào quyển sách đố về số của ông, in lần đầu năm 1612. W. W. Rouse Ball kể lại, lấy ví dụ mỗi bước nhiều nhất là sáu và đích là năm mươi, đúng trò chơi trong truyện này. Ông nêu các số chìa khóa $43$, $36$, $29$, $22$, $15$, $8$ và $1$, rồi nói rằng người đi trước đáng ra phải thắng. Vậy là hơn bốn trăm năm nay ai cũng đọc được nên nói số mấy, mà người ta vẫn chơi.

*Nguồn: [W. W. Rouse Ball, Mathematical Recreations and Essays](https://www.gutenberg.org/ebooks/26839) và [MacTutor, Claude Gaspard Bachet](https://mathshistory.st-andrews.ac.uk/Biographies/Bachet/).*

**Bầy thỏ sau bức tường.** Trong quyển "Liber abaci" năm 1202, Leonardo thành Pisa, người mà ta gọi là Fibonacci, thả một đôi thỏ vào một chỗ có tường vây quanh. Mỗi tháng mỗi đôi đẻ thêm một đôi, và đôi mới bắt đầu đẻ từ tháng thứ hai. Sau một năm có bao nhiêu đôi? Cộng dần từng tháng, ta có $2$, $3$, $5$, $8$ rồi $13$ đôi sau năm tháng. Đó chính là các số đếm những kiểu đèn lặng lẽ của ta.

*Nguồn: [MacTutor, Fibonacci](https://mathshistory.st-andrews.ac.uk/Biographies/Fibonacci/); phép cộng cho năm tháng là của chúng tôi.*
