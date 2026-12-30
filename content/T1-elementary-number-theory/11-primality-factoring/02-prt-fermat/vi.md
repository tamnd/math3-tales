---
title: Người gác có thể bị lừa
form: 2
quote: "Số nào đến tôi cũng hỏi đúng một câu. Câu hỏi hay lắm. Giờ thì chúng nó ngồi ngoài bậc thềm ôn trước cả rồi."
by: "Bác gác cửa, tay vẫn đóng dấu"
---

Cạnh cánh cửa có một ô cửa sổ, và trước ô cửa sổ là một hàng dài toàn những con số. Số nào cũng đến xin việc. Trong lòng đồi, mỗi ổ khóa cần hai số nguyên tố, nên ai muốn vào ngồi trong ổ khóa thì phải qua bác gác cửa trước đã. Bác có một con dấu, một hộp huy hiệu và một câu hỏi. Đến lượt số $7$, bác hỏi $2^6$ chia cho nó thì dư mấy. "Dư một ạ," số $7$ đáp, vì $64=9\cdot7+1$, thế là được phát huy hiệu.

Rồi tới số $9$. Bác hỏi số dư của $2^8$. Lũy thừa ấy bằng $256=28\cdot9+4$. "Dư bốn," số $9$ nói. Bác gác cửa đóng sập cửa sổ. Số $9$ gõ cửa, hỏi bác đã tìm ra ước nào. Chẳng ước nào cả, bác bảo. Bác không tìm, giờ làm việc ai lại đi làm chuyện giải trí.

Cô bé Alice đứng ngay bên cạnh, nghe hết. Số lớn hơn $1$ mà không nguyên tố thì gọi là **hợp số**. Chưa tìm ra ước nào, sao bác ấy biết một số là hợp số?

![Hình 1. Ô cửa sổ cạnh cánh cửa. Mỗi số n nhận một câu hỏi: 2 lũy thừa n − 1 chia cho n thì dư bao nhiêu?](figs/01-vi.svg)

## Mỗi số một câu hỏi

Với số $n$, bác gác cửa hỏi số dư của $2^{n-1}$ modulo $n$. Số mũ bao giờ cũng kém con số ấy một đơn vị. Nhờ bảng giá, ta đã biết lũy thừa như thế tính rất rẻ, dù số có dài. Vậy hãy cho mấy số lẻ đầu tiên đến cửa sổ, rồi ghi lại chúng trả lời ra sao.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Số dư của $2^{n-1}$ | 1 | 1 | 1 | **4** | 1 | 1 | **4** | 1 | 1 | **4** | 1 |

Ba số $9$, $15$ và $21$ không nói $1$, mà trong hàng cũng chỉ có ba số ấy là hợp số. Các số nguyên tố đều nói $1$. Biết đâu chỉ là số nhỏ nên tình cờ như vậy. Muốn tin bác gác cửa, ta phải hiểu vì sao số nguyên tố *buộc* phải nói $1$.

## Vẫn những chiếc ghế ấy, đổi thứ tự

Lấy số nguyên tố $7$ và một bàn tròn có các chỗ từ $0$ đến $6$. Sáu người khách ngồi ở chỗ $1$ đến chỗ $6$, còn chỗ $0$ để trống. Bây giờ mỗi người nhân số chỗ của mình với $3$ rồi chuyển sang chỗ mang số dư. Người ở chỗ $1$ sang $3$, người ở chỗ $2$ sang $6$, người ở chỗ $3$ sang $2$ vì $9=7+2$.

![Hình 2. Ở bàn 7 chỗ, mỗi người khách đi từ x sang 3x. Đi xong, sáu chiếc ghế lại kín, chỉ khác người ngồi.](figs/02-vi.svg)

Sáu người khách giờ ngồi ở $3,6,2,5,1,4$. Vẫn là sáu chiếc ghế cũ. Không ai phải ngồi chung ghế: nếu $3x$ và $3y$ rơi vào cùng một chỗ thì $3\cdot(x-y)$ chia hết cho $7$. Khi một tích chia hết cho một số nguyên tố thì một trong hai thừa số phải chia hết cho số ấy. Mà $3$ không chia hết cho $7$, hiệu của hai chỗ khác nhau trong các chỗ từ $1$ đến $6$ cũng không. Cũng vì lẽ ấy, không ai rơi vào chỗ $0$.

Giờ nhân số của cả sáu chỗ với nhau, một lần trước khi đổi, một lần sau khi đổi. Vẫn những chiếc ghế ấy nên tích vẫn thế:

$$(3\cdot1)(3\cdot2)(3\cdot3)(3\cdot4)(3\cdot5)(3\cdot6)\equiv1\cdot2\cdot3\cdot4\cdot5\cdot6\pmod7$$

Vế trái thừa ra sáu số $3$, tức là $3^6\cdot720\equiv720$. Có được giản ước số $720$ không? Hai vế ngồi cùng một chỗ nên hiệu của chúng, $720\cdot(3^6-1)$, chia hết cho $7$. Số $7$ là số nguyên tố, nên một trong hai thừa số phải chia hết cho $7$. Thừa số $720$ thì không, vì trong các chỗ từ $1$ đến $6$ chẳng chỗ nào chia hết cho $7$. Vậy $3^6-1$ chia hết cho $7$, tức là $3^6\equiv1$. Thử lại xem: $729=104\cdot7+1$. Cũng theo lối ấy, ở bàn $n$ chỗ bất kỳ, ta được giản ước một thừa số nếu thừa số ấy không có ước chung nào với $n$ ngoài $1$.

Ở đây số $7$ hay số $3$ chẳng có gì đặc biệt. Bàn có thể có $p$ chỗ với $p$ là số nguyên tố nào cũng được, và ta có thể nhân với bất cứ số $a$ nào không chia hết cho $p$. Các vị khách lại ngồi kín những chiếc ghế cũ, và lần nào cũng thừa ra $p-1$ thừa số $a$. Vậy $a^{p-1}\equiv1\pmod p$. Đó là **định lý Fermat nhỏ**.

Nhưng nếu $n$ là hợp số thì sao? Ở bàn $9$ chỗ, nhân với $3$, thì ba người từ chỗ $1$, $4$ và $7$ ngồi chồng lên cùng một ghế, còn hai người khác rơi vào chỗ $0$.

![Hình 3. Vẫn trò ấy ở bàn 9 chỗ. Tám người khách chen nhau trên ba chiếc ghế, vì 3 và 9 có ước chung.](figs/03-vi.svg)

Nhân với $2$ thì bàn $9$ chỗ vẫn yên ổn, ai cũng có ghế riêng. Nhưng lúc ấy tích của các chỗ là $40\,320$, mà số này chia hết cho $9$. Dòng tính ở trên bây giờ chỉ còn nói $0\equiv0$, dù lũy thừa $2^8$ có là bao nhiêu. Ta không giản ước được, lập luận chẳng cho biết gì về lũy thừa, nên số dư có thể là $4$.

## Chuyện tối qua ở cánh cửa

Bác gác cửa biết là nhờ thế. Nếu $9$ là số nguyên tố, nó phải nói $1$. Nó lại nói $4$. Vậy nó là hợp số, và chẳng cần đến một ước nào cả. Cách này gọi là **phép kiểm tra Fermat**, và số $a$ trong câu hỏi gọi là **cơ số**.

Alice và Oliver đã mua lũy thừa của mình từ tối hôm trước, bây giờ mới biết mua về để làm gì. Với cánh cửa, hai bạn tìm được

$$2^{2021026}\equiv414\,493\pmod{2\,021\,027}$$

Số dư không phải là $1$. Vậy số trên cửa là hợp số, và đừng ai gõ cửa. Điều này chắc chắn, dù trong tay ta chưa có ước nào. Tấm biển đòi phần nhỏ hơn, mà lũy thừa thì không nhắc gì đến phần ấy. Cơ số nào cho thấy $n$ là hợp số theo cách này thì gọi là một **nhân chứng**. Nhân chứng ở tòa đã nhìn thấy ai là thủ phạm. Còn nhân chứng ở đây chỉ dám thề là con số có gì đó không ổn, hỏi không ổn chỗ nào thì chịu.

![Hình 4. Hai câu trả lời, và mỗi câu đáng tin đến đâu. Không nói 1 thì chắc chắn không phải số nguyên tố. Nói 1 thì có thể là số nguyên tố.](figs/04-vi.svg)

## Tấm huy hiệu của 341

Oliver thì đã kịp hiểu ngược quy tắc. Ai nói $1$ thì là số nguyên tố, cậu bảo, và xin được cầm con dấu.

Kế tiếp trong hàng là số $341$. Số dư của $2^{340}$ ư? "Dư một ạ," số $341$ nói, và Oliver đóng dấu. Nhưng $341=11\cdot31$. Sao nó lại ra được $1$? Nó có đường tắt: $2^{10}=1024=3\cdot341+1$. Cứ mười bước, lũy thừa của $2$ lại trở về $1$, nên sau $340=34\cdot10$ bước lũy thừa ấy cũng đang ở $1$.

Định lý Fermat nói rằng số nguyên tố trả lời $1$. Định lý không hề nói rằng ngoài ra không ai trả lời như thế. Một hợp số mà vẫn nói $1$ với cơ số $a$ thì gọi là **số giả nguyên tố** cơ số $a$. Bác gác cửa từng bị lừa một lần rồi, nên thủ sẵn câu hỏi thứ hai. Bác hỏi $341$ về $3^{340}$, và nó nói $56$. Thế là phải trả lại huy hiệu.

Chuyện này có hay xảy ra không? Đây là tất cả các số lẻ từ $3$ đến $9999$, số nào cũng bị hỏi với cơ số $2$.

| Số lẻ từ $3$ đến $9999$ | Bao nhiêu số |
|---|---:|
| Số nguyên tố, nói $1$ | 1228 |
| Số giả nguyên tố, cũng nói $1$ | 22 |
| Các số còn lại, bị mời về | 3749 |

Vậy trong $1250$ tấm huy hiệu có $22$ tấm phát nhầm, chưa tới hai phần trăm. Oliver bèn nảy ra một kế: một câu hỏi đã tốt thì hỏi tất cả các câu hẳn phải hoàn hảo.

## 561 thuộc hết bài

Kế tiếp là số $561$. Đó là một con số rất có nền nếp. $2^{560}$? Dư một. $4^{560}$? Dư một. $5^{560}$? Dư một. Bác gác cửa hỏi nó với mọi cơ số từ $1$ đến $560$ không có ước chung nào với $561$ ngoài $1$. Có $320$ cơ số như vậy, lần nào nó cũng nói $1$ và nhận đủ $320$ tấm huy hiệu. Những cơ số khác, như $3$, thì làm nó lộ tẩy, vì $3^{560}$ dư $375$. Nhưng ai hỏi bằng số $3$ là đã cầm sẵn một ước trong tay, cần gì đến lũy thừa nữa. Nhận xong tấm huy hiệu cuối cùng, $561$ cúi chào, cúi thật sâu, với ngần ấy sắt tây trên ngực, và vỡ ra làm ba mảnh.

::: {.verse}
**Trò giỏi nhất lớp**

| Hỏi câu nào cũng thuộc bài,
|     Đeo ba lớp sắt trải dài ngực anh.
| Cúi chào một cái thật nhanh,
|     Vỡ ra ba mảnh, lăn quanh sàn nhà.
| Bác thò tay xuống nhặt qua:
|     Số ba, mười một, còn xa một phần.
| Phần kia lăn tít ra sân,
|     Ấy là mười bảy, chẳng cần chào ai.
:::

![Hình 5. Số 561 sau khi cúi chào. Ba mảnh là 3, 11 và 17.](figs/05-vi.svg)

Làm sao một con số lại giỏi được thế? Hãy nhìn từng mảnh, mỗi mảnh ngồi ở chiếc bàn nhỏ của mình. Lấy một cơ số $a$ không có ước chung nào với $561$ ngoài $1$. Bắt đầu ở chỗ $1$ rồi cứ nhân mãi với $a$. Ở bàn $3$ chỗ, theo định lý Fermat, sau $2$ bước ta lại đứng ở chỗ $1$. Ở bàn $11$ chỗ thì sau $10$ bước, ở bàn $17$ chỗ thì sau $16$ bước. Giờ nhìn đến số mũ: $560=280\cdot2=56\cdot10=35\cdot16$. Sau $560$ bước, cả ba bàn cùng ở chỗ $1$ vào đúng một lúc.

![Hình 6. Các lũy thừa của a ở ba chiếc bàn nhỏ bên trong 561. Mỗi chấm là một bước, chấm màu cam là chỗ 1, nơi xuất phát. Sau 560 bước, bàn nào cũng vừa đi trọn một số vòng, nên cả ba cùng dừng ở 1.](figs/06-vi.svg)

Vậy với mỗi cơ số $a$ như thế, $a^{560}-1$ chia hết cho $3$, cho $11$ và cho $17$. Đó là ba số nguyên tố khác nhau, nên hiệu ấy chia hết cho tích của chúng là $561$. Và câu trả lời là $1$. Một hợp số $n$ mà nói $1$ với mọi cơ số không có ước chung nào với $n$ ngoài $1$ thì gọi là **số Carmichael**. Công thức nấu món này là quy tắc Korselt: lấy mấy số nguyên tố khác nhau đem nhân lại, sao cho với mỗi phần $p$, số $n-1$ chia hết cho $p-1$. Đây là ba số nhỏ nhất.

| $n$ | Các phần $p$ | $p-1$ | $n-1$ |
|---:|---|---|---|
| 561 | 3, 11, 17 | 2, 10, 16 | 560 = 280 · 2 = 56 · 10 = 35 · 16 |
| 1105 | 5, 13, 17 | 4, 12, 16 | 1104 = 276 · 4 = 92 · 12 = 69 · 16 |
| 1729 | 7, 13, 19 | 6, 12, 18 | 1728 = 288 · 6 = 144 · 12 = 96 · 18 |

Chỉ cần một trong các số $p-1$ không khớp là hỏng việc: ở $341$, số $31$ cần $30$ bước, mà $340$ không chia hết cho $30$. Dưới $10\,000$ chỉ có bảy số Carmichael. Nhưng từ năm 1994 người ta đã chứng minh rằng chúng nhiều vô hạn.

Oliver hỏi thế sao bác không chọn luôn một cơ số như $3$, có ước chung với con số. Với $561$ thì tìm cơ số ấy dễ thôi. Nhưng nếu mọi phần của một số Carmichael đều dài cả trăm chữ số thì đoán hú họa khó mà mong trúng được.

## Con đường đã đi

![Hình 7. Từ một câu hỏi đến những số trả lời được mọi câu.](figs/07-vi.svg)

::: {.verse}
**Hai câu trả lời**

| Số nào chẳng nói "một" đâu,
|     Mời về, khỏi phải hỏi câu thứ nhì.
| Còn như nói "một", khoan ghi,
|     Thật thì nói thế, giả thì nói theo.
| Tấm huy hiệu ấy ai đeo,
|     Đeo rồi vẫn phải dõi theo ít nhiều.
:::

Bác gác cửa quét $561$ lại thành một đống rồi đặt xuống cuối hàng. Câu hỏi này vẫn dùng được, bác nói. Không nói $1$ thì đã được chứng minh là hợp số, còn nói $1$ thì coi như có thư giới thiệu. Phần lớn hợp số trượt ngay từ câu đầu, mà một câu chỉ tốn một lũy thừa. Bác chỉ bực là có những số học thuộc lòng mọi câu trả lời. Alice thì nghĩ có lẽ câu hỏi chưa đủ sắc, vì nó chỉ nghe chữ cuối cùng của cả một phép tính dài. Có câu hỏi nào mà đến $561$ cũng không ôn trước được không?

## Bí mật toán học

> **Định lý Fermat nhỏ:** nếu $p$ là số nguyên tố và $a$ không chia hết cho $p$ thì $a^{p-1}\equiv1\pmod p$.
>
> **Phép kiểm tra Fermat:** cho $1<a<n$. Nếu $a^{n-1}\not\equiv1\pmod n$ thì $n$ là hợp số, và $a$ là một nhân chứng. Nếu $a^{n-1}\equiv1$ thì chưa kết luận được gì. Khi $n$ là hợp số mà vẫn có $a^{n-1}\equiv1$, ta gọi $n$ là số giả nguyên tố cơ số $a$, và gọi $a$ là một kẻ nói dối cho $n$.
>
> **Số Carmichael:** hợp số $n$ thỏa mãn $a^{n-1}\equiv1\pmod n$ với mọi $a$ sao cho $\gcd(a,n)=1$.
>
> **Quy tắc Korselt:** hợp số $n$ là số Carmichael khi và chỉ khi $n$ là tích của các số nguyên tố đôi một khác nhau và $n-1$ chia hết cho $p-1$ với mọi ước nguyên tố $p$ của $n$.

Cách đọc các ký hiệu: $\not\equiv$ nghĩa là hai số dư khác nhau. $\gcd(a,n)$ là ước chung lớn nhất của $a$ và $n$, sách ở trường viết là ƯCLN. Khi ước ấy bằng $1$, hai số nguyên tố cùng nhau, tức là không có phần nào chung. "Hợp số" là số lớn hơn $1$ và không nguyên tố.

Câu chuyện đã cho thấy một nửa quy tắc Korselt: số nào dựng theo cách ấy thì lần nào cũng nói $1$. Nửa kia bảo rằng ngoài ra không còn số Carmichael nào khác. Ở đây ta tạm tin nửa kia. Muốn chứng minh, phải có một chuyến đi ghé qua mọi chỗ, trừ chỗ $0$, của chiếc bàn có số chỗ là số nguyên tố, và chuyến đi ấy sẽ trở lại ở phần sau của chương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Fermat nhỏ | Sáu chiếc ghế cũ, người ngồi khác | Biết số nguyên tố phải trả lời gì |
| Phép kiểm tra Fermat | Một câu hỏi ở ô cửa sổ | Loại hợp số mà không cần tìm ước |
| Nhân chứng | Người thề là có gì đó không ổn, nhưng không biết chỗ nào | Chứng minh một số là hợp số |
| Số giả nguyên tố | Số $341$ đeo huy hiệu | Nhớ rằng nói $1$ chưa phải là chứng minh |
| Số Carmichael | Ba chiếc bàn nhỏ cùng dừng ở $1$ | Hiểu vì sao câu hỏi này chưa đủ, dù chọn cơ số nào |

## Thử nghĩ xem

1. Số $15$ nói $4$ với cơ số $2$. Với cơ số $4$ nó nói gì, và vì sao đoán được ngay mà chưa cần tính dài dòng?
2. $2821=7\cdot13\cdot31$. Đây có phải số Carmichael không? Nếu thay $31$ bằng $29$ thì sao?
3. Tích của đúng hai số nguyên tố khác nhau có thể là số Carmichael không? Gọi $q$ là phần lớn hơn, rồi thử xem $n-1$ có chia hết cho $q-1$ được không.

::: {.answers}
**Lời giải.** 1. Nó nói $1$. Vì $4^2=16$ dư $1$ nên mọi lũy thừa bậc chẵn của $4$ đều dư $1$, mà $14$ là số chẵn. 2. Có: $2820=470\cdot6=235\cdot12=94\cdot30$. Thay bằng $29$ thì được $2639$, mà $2638$ chia cho $28$ dư $6$. Phần nào cũng phải khớp. 3. Không. Cho $n=p\cdot q$ với $p<q$. Khi đó $n-1=p\cdot(q-1)+(p-1)$. Nếu $n-1$ chia hết cho $q-1$ thì $p-1$ cũng phải chia hết cho $q-1$, mà $p-1$ nhỏ hơn $q-1$ và khác $0$. Vậy số Carmichael có ít nhất ba phần.
:::

## Ghi chú lịch sử

**Một danh sách không có hồi kết.** Ngày 18 tháng 10 năm 1640, Pierre de Fermat viết thư cho Bernard Frenicle, nói rằng $a^p-a$ luôn chia hết cho số nguyên tố $p$. Khi $a$ không chia hết cho $p$, điều ấy chính là số $1$ ở ô cửa sổ. Năm 1899, Alwin Korselt viết ra quy tắc cho những số có cùng tính chất mà không nguyên tố. Năm 1910, Robert Carmichael chỉ ra số $561$ và viết rằng danh sách những số như thế có lẽ kéo dài được mãi. Ông viết "có lẽ" là phải, vì chưa ai chứng minh được. Máy tính đếm được $105\,212$ số như vậy cho tới $10^{15}$, nhưng đếm thì chưa phải là chứng minh. Đến năm 1994, chứng minh của William Alford, Andrew Granville và Carl Pomerance mới được công bố: danh sách ấy vô hạn.

*Nguồn: W. R. Alford, A. Granville và C. Pomerance, "There are infinitely many Carmichael numbers", Annals of Mathematics 139 (1994), trang 703.*
