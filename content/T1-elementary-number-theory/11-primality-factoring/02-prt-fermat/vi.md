---
title: Người gác có thể bị lừa
form: 2
quote: "Số nào đến tôi cũng hỏi đúng một câu. Câu hỏi hay lắm. Giờ thì chúng nó ngồi ngoài bậc thềm ôn trước cả rồi."
by: "Bác gác cửa, tay vẫn đóng dấu"
---

Cạnh cánh cửa có một ô cửa sổ, và trước ô cửa sổ là một hàng dài toàn những con số. Số nào cũng đến xin việc. Trong lòng đồi, mỗi ổ khóa cần hai số nguyên tố, nên ai muốn vào ngồi trong ổ khóa thì phải qua bác gác cửa trước đã. Bác có một con dấu, một hộp huy hiệu và một câu hỏi. Đến lượt số $7$, bác hỏi $2^6$ chia cho nó thì dư mấy. "Dư một ạ," số $7$ đáp, vì $64=9\cdot7+1$, thế là được phát huy hiệu.

Rồi tới số $9$. Bác hỏi số dư của $2^8$. Lũy thừa ấy bằng $256=28\cdot9+4$. "Dư bốn," số $9$ nói. Bác gác cửa đóng sập cửa sổ. Số $9$ gõ cửa, hỏi bác đã tìm ra ước nào. Chẳng ước nào cả, bác bảo. Bác không tìm, giờ làm việc ai lại đi làm chuyện giải trí.

Cô bé Alice đứng ngay bên cạnh, nghe hết. Chưa tìm được số nào chia hết nó, sao bác ấy biết một số không phải là số nguyên tố?

![Hình 1. Ô cửa sổ cạnh cánh cửa. Mỗi số n nhận một câu hỏi: 2 lũy thừa n − 1 chia cho n thì dư bao nhiêu?](figs/01-vi.svg)

## Mỗi số một câu hỏi

Với số $n$, bác gác cửa hỏi số dư của $2^{n-1}$ modulo $n$. Số mũ bao giờ cũng kém con số ấy một đơn vị. Nhờ bảng giá, ta đã biết lũy thừa như thế tính rất rẻ, dù số có dài. Vậy hãy cho mấy số lẻ đầu tiên đến cửa sổ, rồi ghi lại chúng trả lời ra sao.

| $n$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Số dư của $2^{n-1}$ | 1 | 1 | 1 | **4** | 1 | 1 | **4** | 1 | 1 | **4** | 1 |

Ba số $9$, $15$ và $21$ không nói $1$, mà trong hàng cũng chỉ có ba số ấy không phải số nguyên tố. Các số nguyên tố đều nói $1$. Biết đâu chỉ là số nhỏ nên tình cờ như vậy. Muốn tin bác gác cửa, ta phải hiểu vì sao số nguyên tố *buộc* phải nói $1$.

## Vẫn những chiếc ghế ấy, đổi thứ tự

Lấy số nguyên tố $7$ và một bàn tròn có các chỗ từ $0$ đến $6$. Sáu người khách ngồi ở chỗ $1$ đến chỗ $6$, còn chỗ $0$ để trống. Bây giờ mỗi người nhân số chỗ của mình với $3$ rồi chuyển sang chỗ mang số dư. Người ở chỗ $1$ sang $3$, người ở chỗ $2$ sang $6$, người ở chỗ $3$ sang $2$ vì $9=7+2$.

![Hình 2. Ở bàn 7 chỗ, mỗi người khách đi từ x sang 3x. Đi xong, sáu chiếc ghế lại kín, chỉ khác người ngồi.](figs/02-vi.svg)

Sáu người khách giờ ngồi ở $3,6,2,5,1,4$. Vẫn là sáu chiếc ghế cũ. Không ai phải ngồi chung ghế: nếu $3x$ và $3y$ rơi vào cùng một chỗ thì $7$ chia hết $3\cdot(x-y)$. Một số nguyên tố đã chia hết một tích thì phải chia hết một trong hai thừa số. Mà $7$ không chia hết $3$, cũng không chia hết hiệu của hai chỗ khác nhau trong các chỗ từ $1$ đến $6$. Cũng vì lẽ ấy, không ai rơi vào chỗ $0$.

Giờ nhân số của cả sáu chỗ với nhau, một lần trước khi đổi, một lần sau khi đổi. Vẫn những chiếc ghế ấy nên tích vẫn thế:

$$(3\cdot1)(3\cdot2)(3\cdot3)(3\cdot4)(3\cdot5)(3\cdot6)\equiv1\cdot2\cdot3\cdot4\cdot5\cdot6\pmod7$$

Vế trái dư ra sáu số $3$, tức là $3^6\cdot720\equiv720$. Số $720$ không chia hết cho $7$ nên ta giản ước được, còn lại $3^6\equiv1$. Thử lại xem: $729=104\cdot7+1$.

Ở đây số $7$ hay số $3$ chẳng có gì đặc biệt. Bàn có thể có $p$ chỗ với $p$ là số nguyên tố nào cũng được, và ta có thể nhân với bất cứ số $a$ nào không chia hết cho $p$. Các vị khách lại ngồi kín những chiếc ghế cũ, và lần nào cũng dư ra $p-1$ thừa số $a$. Vậy $a^{p-1}\equiv1\pmod p$. Đó là **định lý Fermat nhỏ**.

Nhưng nếu $n$ không phải số nguyên tố thì sao? Ở bàn $9$ chỗ, nhân với $3$, thì ba người từ chỗ $1$, $4$ và $7$ ngồi chồng lên cùng một ghế, còn hai người khác rơi vào chỗ $0$.

![Hình 3. Vẫn trò ấy ở bàn 9 chỗ. Tám người khách chen nhau trên ba chiếc ghế, vì 3 và 9 có ước chung.](figs/03-vi.svg)

Nhân với $2$ thì bàn $9$ chỗ vẫn yên ổn, ai cũng có ghế riêng. Nhưng lúc ấy tích của các chỗ là $40\,320$, mà số này chia hết cho $9$. Hai vế cùng bằng $0$, mà số $0$ thì không giản ước được. Lập luận đến đây là tắc, nên số dư có thể là $4$.

## Chuyện tối qua ở cánh cửa

Bác gác cửa biết là nhờ thế. Nếu $9$ là số nguyên tố, nó phải nói $1$. Nó lại nói $4$. Vậy nó không phải số nguyên tố, và chẳng cần đến một ước nào cả. Cách này gọi là **phép kiểm tra Fermat**, và số $a$ trong câu hỏi gọi là **cơ số**.

Alice và Oliver đã mua lũy thừa của mình từ tối hôm trước, bây giờ mới biết mua về để làm gì. Với cánh cửa, hai bạn tìm được

$$2^{2021026}\equiv414\,493\pmod{2\,021\,027}$$

Số dư không phải là $1$. Vậy số trên cửa không phải số nguyên tố, và đừng ai gõ cửa. Điều này chắc chắn chẳng kém gì đã cầm cả hai phần của con số trong tay. Có điều hai phần ấy ta chưa có. Tấm biển đòi phần nhỏ hơn, mà lũy thừa thì không nhắc gì đến phần ấy. Cơ số nào cho thấy $n$ không phải số nguyên tố theo cách này thì gọi là một **nhân chứng**. Nhân chứng ở tòa đã nhìn thấy ai là thủ phạm. Còn nhân chứng ở đây chỉ dám thề là con số có gì đó không ổn, hỏi không ổn chỗ nào thì chịu.

![Hình 4. Hai câu trả lời và giá trị của chúng. Không nói 1 thì chắc chắn không phải số nguyên tố. Nói 1 thì có thể là số nguyên tố.](figs/04-vi.svg)

## Tấm huy hiệu của 341

Oliver thì đã kịp đọc ngược quy tắc. Ai nói $1$ thì là số nguyên tố, cậu bảo, và thích ý ấy đến nỗi xin được cầm con dấu.

Kế tiếp trong hàng là số $341$. Số dư của $2^{340}$ ư? "Dư một ạ," số $341$ nói, và Oliver đóng dấu. Nhưng $341=11\cdot31$. Sao nó lại ra được $1$? Nó có đường tắt: $2^{10}=1024=3\cdot341+1$. Cứ mười bước, lũy thừa của $2$ lại trở về $1$, nên sau $340=34\cdot10$ bước lũy thừa ấy cũng đang ở $1$.

Định lý Fermat nói rằng số nguyên tố trả lời $1$. Định lý không hề nói rằng ngoài ra không ai trả lời như thế. Một số không nguyên tố mà vẫn nói $1$ với cơ số $a$ thì gọi là **số giả nguyên tố** cơ số $a$. Bác gác cửa từng bị lừa một lần rồi, nên thủ sẵn câu hỏi thứ hai. Bác hỏi $341$ về $3^{340}$, và nó nói $56$. Thế là phải trả lại huy hiệu.

Chuyện này có hay xảy ra không? Đây là tất cả các số lẻ từ $3$ đến $9999$, số nào cũng bị hỏi với cơ số $2$.

| Số lẻ từ $3$ đến $9999$ | Bao nhiêu số |
|---|---:|
| Số nguyên tố, nói $1$ | 1228 |
| Số giả nguyên tố, cũng nói $1$ | 22 |
| Các số còn lại, bị mời về | 3749 |

Vậy trong $1250$ tấm huy hiệu có $22$ tấm phát nhầm, chưa tới hai phần trăm. Người gác như thế là được việc, nhưng chưa phải là chắc chắn. Oliver bèn nảy ra một kế: một câu hỏi đã tốt thì hỏi tất cả các câu hẳn phải hoàn hảo.

## 561 thuộc hết bài

Kế tiếp là số $561$. Đó là một con số rất có nền nếp. $2^{560}$? Dư một. $4^{560}$? Dư một. $5^{560}$? Dư một. Bác gác cửa hỏi nó với mọi cơ số từ $1$ đến $560$ không có ước chung với $561$. Có $320$ cơ số như vậy, nó trả lời đúng cả $320$ câu và nhận $320$ tấm huy hiệu. Rồi nó cúi chào, cúi thật sâu, với ngần ấy sắt tây trên ngực, và rơi ra làm ba mảnh.

::: {.verse}
**Trò giỏi nhất lớp**

| Hỏi câu nào cũng thuộc bài,
|     Đeo ba lớp sắt trải dài ngực anh.
| Cúi chào một cái thật nhanh,
|     Lăn ra ba mảnh, tan tành áo hoa.
| Bác thò tay xuống nhặt qua:
|     Số ba, mười một, còn xa một phần.
| Phần kia lăn tới cạnh chân,
|     Nhìn ra mười bảy, tần ngần chưa lên.
:::

![Hình 5. Số 561 sau khi cúi chào. Ba mảnh là 3, 11 và 17.](figs/05-vi.svg)

Làm sao một con số lại giỏi được thế? Hãy nhìn từng mảnh, mỗi mảnh ngồi ở chiếc bàn nhỏ của mình. Ở bàn $3$ chỗ, theo định lý Fermat, lũy thừa nào cũng trở về $1$ sau $2$ bước. Ở bàn $11$ chỗ thì sau $10$ bước, ở bàn $17$ chỗ thì sau $16$ bước. Giờ nhìn đến số mũ: $560=280\cdot2=56\cdot10=35\cdot16$. Sau $560$ bước, cả ba bàn cùng ở chỗ $1$ vào đúng một lúc.

![Hình 6. Ba chiếc bàn nhỏ bên trong 561. Sau 560 bước, bàn nào cũng vừa đi trọn một số vòng, nên cả ba cùng dừng ở 1.](figs/06-vi.svg)

Vậy $a^{560}-1$ chia hết cho $3$, cho $11$ và cho $17$. Đó là ba số nguyên tố khác nhau, nên hiệu ấy chia hết cho tích của chúng là $561$. Và câu trả lời là $1$. Một số không nguyên tố mà nói $1$ với mọi cơ số không có ước chung với nó thì gọi là **số Carmichael**. Công thức nấu món này là quy tắc Korselt: lấy mấy số nguyên tố khác nhau đem nhân lại, sao cho với mỗi phần $p$, số $p-1$ chia hết $n-1$. Đây là ba số nhỏ nhất.

| $n$ | Các phần $p$ | $p-1$ | $n-1$ |
|---:|---|---|---|
| 561 | 3, 11, 17 | 2, 10, 16 | 560 = 280 · 2 = 56 · 10 = 35 · 16 |
| 1105 | 5, 13, 17 | 4, 12, 16 | 1104 = 276 · 4 = 92 · 12 = 69 · 16 |
| 1729 | 7, 13, 19 | 6, 12, 18 | 1728 = 288 · 6 = 144 · 12 = 96 · 18 |

Chỉ cần một trong các số $p-1$ không khớp là hỏng việc: ở $341$, số $31$ cần $30$ bước, mà $30$ không chia hết $340$. Dưới $10\,000$ chỉ có bảy số Carmichael. Nhưng từ năm 1994 người ta đã chứng minh rằng chúng nhiều vô hạn.

Oliver hỏi thế cơ số $3$ thì sao. Hỏi vặn thế là đúng chỗ. $3^{560}$ dư $375$, và $561$ lộ tẩy. Nhưng $3$ là một phần của $561$, ai đoán trúng nó là đã cầm sẵn một ước trong tay. Vả lại $5+6+1=12$ chia hết cho $3$, nên chuyện này nhìn là biết, cần gì tới huy hiệu. Còn nếu mọi phần của một số Carmichael đều dài cả trăm chữ số thì đoán hú họa đến bao giờ mới trúng.

## Con đường đã đi

![Hình 7. Từ một câu hỏi đến những số trả lời được mọi câu.](figs/07-vi.svg)

::: {.verse}
**Hai câu trả lời**

| Số nào chẳng nói "một" đâu,
|     Mời về, khỏi phải hỏi câu thứ nhì.
| Còn như nói "một", khoan đi,
|     Thật thì nói thế, giả thì nói theo.
| Tấm huy hiệu ấy ai đeo,
|     Đeo rồi vẫn phải dõi theo ít nhiều.
:::

Bác gác cửa quét $561$ lại thành một đống rồi đặt xuống cuối hàng. Câu hỏi này vẫn dùng được, bác nói. Đã trượt là trượt hẳn, còn đỗ thì coi như có thư giới thiệu. Phần lớn số không đạt trượt ngay từ câu đầu, mà một câu chỉ tốn một lũy thừa. Bác chỉ bực là có những số học thuộc lòng mọi câu trả lời. Alice thì nghĩ có lẽ câu hỏi chưa đủ sắc, vì nó chỉ nghe chữ cuối cùng của cả một phép tính dài. Có câu hỏi nào mà đến $561$ cũng không ôn trước được không?

## Bí mật toán học

> **Định lý Fermat nhỏ:** nếu $p$ là số nguyên tố và $p$ không chia hết $a$ thì $a^{p-1}\equiv1\pmod p$.
>
> **Phép kiểm tra Fermat:** cho $1<a<n$. Nếu $a^{n-1}\not\equiv1\pmod n$ thì $n$ là hợp số, và $a$ là một nhân chứng. Nếu $a^{n-1}\equiv1$ thì chưa kết luận được gì. Khi $n$ là hợp số mà vẫn có $a^{n-1}\equiv1$, ta gọi $n$ là số giả nguyên tố cơ số $a$, và gọi $a$ là một kẻ nói dối cho $n$.
>
> **Số Carmichael:** hợp số $n$ thỏa mãn $a^{n-1}\equiv1\pmod n$ với mọi $a$ sao cho $\gcd(a,n)=1$.
>
> **Quy tắc Korselt:** hợp số $n$ là số Carmichael khi và chỉ khi $n$ là tích của các số nguyên tố đôi một khác nhau và $p-1$ chia hết $n-1$ với mọi ước nguyên tố $p$ của $n$.

Cách đọc các ký hiệu: $\not\equiv$ nghĩa là hai số dư khác nhau. $\gcd(a,n)$ là ước chung lớn nhất của $a$ và $n$. Khi ước ấy bằng $1$, hai số nguyên tố cùng nhau, tức là không có phần nào chung. "Hợp số" là số lớn hơn $1$ và không nguyên tố.

Câu chuyện đã cho thấy một nửa quy tắc Korselt: số nào dựng theo cách ấy thì lần nào cũng nói $1$. Nửa kia bảo rằng ngoài ra không còn số Carmichael nào khác. Ở đây ta tạm tin nửa kia. Muốn chứng minh, phải có một cuộc đi dạo ghé qua mọi chỗ của chiếc bàn nguyên tố, và cuộc đi dạo ấy sẽ trở lại ở phần sau của chương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Fermat nhỏ | Sáu chiếc ghế cũ, người ngồi khác | Biết số nguyên tố phải trả lời gì |
| Phép kiểm tra Fermat | Một câu hỏi ở ô cửa sổ | Loại hợp số mà không cần tìm ước |
| Nhân chứng | Người thề là có gì đó không ổn, nhưng không biết chỗ nào | Chứng minh một số không phải số nguyên tố |
| Số giả nguyên tố | Số $341$ đeo huy hiệu | Nhớ rằng nói $1$ chưa phải là chứng minh |
| Số Carmichael | Ba chiếc bàn nhỏ cùng dừng ở $1$ | Hiểu vì sao hỏi thêm cùng một kiểu câu thì vô ích |

## Thử nghĩ xem

1. Số $15$ nói $4$ với cơ số $2$. Với cơ số $4$ nó nói gì, và vì sao đoán được ngay mà chưa cần tính dài dòng?
2. $2821=7\cdot13\cdot31$. Đây có phải số Carmichael không? Nếu thay $31$ bằng $29$ thì sao?
3. Tích của đúng hai số nguyên tố khác nhau có thể là số Carmichael không? Gọi $q$ là phần lớn hơn, rồi thử xem $q-1$ có chia hết $n-1$ được không.

::: {.answers}
**Lời giải.** 1. Nó nói $1$. Vì $4^2=16$ dư $1$ nên mọi lũy thừa bậc chẵn của $4$ đều dư $1$, mà $14$ là số chẵn. 2. Có: $2820=470\cdot6=235\cdot12=94\cdot30$. Thay bằng $29$ thì được $2639$, mà $2638$ chia cho $28$ dư $6$. Thiếu một phần nào khớp là hỏng. 3. Không. Cho $n=p\cdot q$ với $p<q$. Khi đó $n-1=p\cdot(q-1)+(p-1)$. Nếu $q-1$ chia hết $n-1$ thì cũng phải chia hết $p-1$, mà $p-1$ nhỏ hơn $q-1$ và khác $0$. Vậy số Carmichael có ít nhất ba phần.
:::

## Ghi chú lịch sử

**Một danh sách không có hồi kết.** Ngày 18 tháng 10 năm 1640, Pierre de Fermat viết thư cho Bernard Frenicle, nói rằng số nguyên tố $p$ luôn chia hết $a^p-a$. Khi $p$ không chia hết $a$, điều ấy chính là số $1$ ở ô cửa sổ. Năm 1899, Alwin Korselt viết ra quy tắc cho những số có cùng tính chất mà không nguyên tố. Năm 1910, Robert Carmichael chỉ ra số $561$ và viết rằng danh sách những số như thế có lẽ kéo dài được mãi. Ông viết "có lẽ" là phải, vì chưa ai chứng minh được. Máy tính đếm được $105\,212$ số như vậy cho tới $10^{15}$, nhưng đếm thì chưa phải là chứng minh. Đến năm 1994, chứng minh của William Alford, Andrew Granville và Carl Pomerance mới được công bố: danh sách ấy vô hạn. Bác gác cửa sẽ luôn cần một câu hỏi hay hơn.

*Nguồn: W. R. Alford, A. Granville và C. Pomerance, "There are infinitely many Carmichael numbers", Annals of Mathematics 139 (1994), trang 703.*
