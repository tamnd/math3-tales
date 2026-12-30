---
title: Trước khi đèn tắt
form: 2
quote: "Tôi chưa tắt giữa đường lần nào. Thấy cậu ấy chuẩn bị chu đáo thế mà tôi ngượng."
by: "Chiếc đèn lồng"
---

Chiếc đèn lồng bà Tullakarr xách đi giữa các ngọn đèn có một lệ riêng. Ở mốc $n$, đèn nhận dầu cho đúng $n$ bước, không thêm một giọt. Ở nhà 7, đèn được rót cho bảy bước, vậy là cháy đến mốc 14. Ở mốc 100 đèn được rót cho một trăm bước, cháy đến mốc 200. Nếu gặp được một nhà trước khi đèn tắt thì bà lại rót dầu. Nếu không thì bà đứng trong bóng tối, đâu đó giữa hai ngọn đèn, với một cái thang.

Alice nhớ đến những quãng trống dài của buổi tối đầu tiên. Có chỗ 999 mốc liền không có nhà, có chỗ một triệu mốc, muốn dài bao nhiêu cũng có. Oliver cũng nhớ, và cậu đã sửa soạn hành lý.

::: {.verse}
**Phòng khi trời tối**

| Phòng khi đèn tắt giữa đường,
| Oliver gói chiếc giường vào bao,
| Cuộn dây, cái trống, cây sào,
| Với khoanh giò lụa buộc vào quai trên.
|
| Đi hoài, đèn lại nối đèn,
| Nhà nào cũng sáng, đêm quên lối về.
| Hành trang cậu vác nặng ghê,
| Riêng khoanh giò lụa chẳng hề còn đâu.
:::

## Dầu và những mốc trống

Có thật là nguy hiểm không? Những quãng trống dài mà ta biết đều bắt đầu ở những mốc khổng lồ. 999 mốc trống kia nằm sau mốc $1000!+1$, một số có hơn hai nghìn chữ số. Nhưng đứng ở mốc như thế thì đèn lồng cũng được rót một lượng dầu khổng lồ. Một quãng trống chỉ nguy hiểm khi dài hơn cả con đường ở sau lưng bạn.

Vậy câu hỏi là thế này. Nếu bạn đứng ở mốc $n$ thì trong các mốc từ $n+1$ đến $2n$ có phải lúc nào cũng có một nhà không?

Chỉ bỏ chút công là đã biết được khá nhiều. Xuất phát từ nhà 2, và lần nào cũng đi đến nhà xa nhất mà đèn lồng tới được.

![Hình 1. Dây những nhà xa nhất. Trên con đường này, càng xa các mốc càng được vẽ sát nhau, sao cho mỗi lần gấp đôi luôn dài bằng nhau.](figs/01-vi.svg)

Từ 2 đi được đến 3, rồi đến 5, 7, 13, 23, 43, 83, 163, 317 và 631. Mỗi số nhỏ hơn hai lần số đứng trước. Mười một nhà, và đèn chưa tắt lần nào. Dây nhà này không chỉ giúp người đang đứng ở một trong các nhà ấy. Nếu bạn đứng ở mốc 50, hãy lấy nhà kế tiếp trong dây, là 83. Từ 43 đèn còn tới được 83. Bạn đứng xa hơn 43, dầu nhiều hơn mà đường lại ngắn hơn, nên cũng tới được. Cứ thế, dây nhà này giúp được ở mọi mốc trước 631.

| Bạn đứng ở | Dầu đủ đến | Nhà kế tiếp | Nhà kế tiếp trong dây |
|---:|---:|---:|---:|
| 10 | 20 | 11 | 13 |
| 50 | 100 | 53 | 83 |
| 100 | 200 | 101 | 163 |
| 600 | 1200 | 601 | 631 |

Oliver muốn nối dây cho dài thêm, và đúng là nối được. Nhà sau đó là 1259. Ngày trước ở Paris có người đã thử mọi mốc đến ba triệu. Nhưng con đường dài hơn ba triệu, dài hơn mọi dây nhà mà người ta đủ kiên nhẫn viết ra. Với tất cả các mốc còn lại, ta cần một lý do.

## Ngôi nhà không có ở đó

Làm sao chứng minh rằng có một thứ, khi không biết thứ ấy ở đâu? Người ta giả sử là không có, rồi đi tìm xem có gì đổ vỡ.

Giả sử bạn đứng ở một mốc $n$ lớn, và từ $n+1$ đến $2n$ không có nhà nào. Có gì khác đi? Bạn sẽ đứng trong bóng tối, nhưng riêng điều đó chưa phải là mâu thuẫn. Chỗ đổ vỡ lại nằm ở nơi khác, xa hẳn con đường. Số ở giữa, $\binom{2n}n$, vẫn còn đấy. Số ấy ít nhất bằng $4^n/(2n)$, và là tích của các số nguyên tố. Hãy hình dung số ấy là một bức tường, gạch là các số nguyên tố. Chiều cao của tường là số chữ số, hay gần như thế, là số mũ của 10. Nhân các số với nhau thì những số mũ ấy cộng lại, nên mỗi thừa số mới là một viên gạch xếp chồng lên. Tường phải cao bao nhiêu thì đã biết. Giờ ta xem ai có thể đã chở gạch đến.

![Hình 2. Con đường đến 2n vào cái đêm không có nhà, và phần mỗi khúc đường góp cho bức tường.](figs/02-vi.svg)

- Các nhà từ $n$ đến $2n$ ngày thường góp nhiều nhất. Đêm nay chẳng có nhà nào.
- Các nhà từ $\frac23n$ đến $n$ không góp gì. Đó là những nhà gặp chính mình trên cầu thang rồi bị giản ước, như bốn chú 7 dạo nọ.
- Các nhà từ $\sqrt{2n}$ đến $\frac23n$ mỗi nhà đến nhiều nhất một lần. Vậy cả nhóm góp nhiều nhất là tích của mọi số nguyên tố đến $\frac23n$, và tích này có nắp đậy: nhỏ hơn $4^{2n/3}$.
- Các nhà đến $\sqrt{2n}$ có thể mang theo cả một lũy thừa, nhưng mỗi nhà vác không quá $2n$. Mà số nhà ấy ít hơn $\sqrt{2n}$, vì mốc 1 để trống. Cả nhóm góp ít hơn $(2n)^{\sqrt{2n}}$.

Thế là hết. Từng dòng trong danh sách này ta đã tìm ra ở hai truyện vừa rồi. Gộp lại, chúng thành một bảng kê gạch.

## Bác thợ xây đếm gạch

Lấy $n=5000$. Bức tường ít nhất là $4^{5000}/10\,000$, chừng $10^{3006}$. Các nhà ở khúc giữa góp nhiều nhất $4^{3333{,}3}$, chừng $10^{2007}$. Các nhà nhỏ, chưa tới một trăm nhà, mỗi nhà nhiều nhất $10\,000=10^4$, góp ít hơn $10^{400}$. Chồng lên nhau vẫn dưới $10^{2407}$, vì $2007+400=2407$. Gom hết gạch lại vẫn còn thiếu sáu trăm chữ số.

Thế mà bức tường vẫn đứng đó. Vậy phải có những viên gạch khác, và chúng chỉ có thể đến từ các nhà giữa 5000 và 10 000. Phải có những nhà như thế. Chưa ai nhìn thấy nhà nào, và ta cũng không biết chúng nằm ở đâu. Nhưng nếu không có chúng thì một con số mà ai cũng tính được sẽ hóa ra quá nhỏ.

| $n$ | Bức tường ít nhất là | Nếu không có nhà từ $n$ đến $2n$ thì nhỏ hơn | Kết quả |
|---:|---:|---:|---|
| 400 | $10^{237}$ | $10^{243}$ | không có mâu thuẫn |
| 512 | $10^{305}$ | $10^{302}$ | thiếu gạch |
| 1000 | $10^{598}$ | $10^{549}$ | thiếu gạch |
| 5000 | $10^{3006}$ | $10^{2407}$ | thiếu gạch |

Ở dòng đầu tiên thì gạch vẫn đủ, và bảng kê không chứng minh được gì. (Sau mốc 400 vẫn có nhà, chỉ là cách chứng minh này không nhìn ra.) Vì thế với những mốc nhỏ, ta cần dây nhà, và dây đi đến tận 631. Từ 512 trở đi thì đã có bảng kê gạch, nên hai phần còn gối lên nhau một chút.

Thế với mọi $n$ lớn hơn, bảng kê có còn cho thấy thiếu gạch không? Tách $4^n$ của bức tường thành $4^{2n/3}\cdot4^{n/3}$. Các nhà ở giữa góp chưa tới thừa số thứ nhất. Vậy còn thiếu thừa số thứ hai, $4^{n/3}$, tức là một phần ba số chữ số. Để bù vào chỗ đó, chỉ có phần góp của các nhà nhỏ, cùng với $2n$, là số lần bức tường có thể nhỏ hơn $4^n$:

$$4^{n/3}<(2n)^{1+\sqrt{2n}}.$$

Vào cái đêm không có nhà, điều này phải đúng. Nhưng hãy nhìn các số mũ. Bên trái là $n/3$, bên phải là chừng $\sqrt{2n}$. Khi $n$ lớn gấp bốn thì số mũ bên trái gấp bốn, số mũ bên phải chỉ gấp chừng hai. Số $2n$ dưới số mũ cũng lớn lên, nhưng một số lớn gấp bốn thì chỉ dài thêm nhiều nhất một chữ số. Vậy một khi vế trái đã vượt lên thì sẽ dẫn trước mãi.

![Hình 3. Số chữ số bị thiếu khi không có nhà từ n đến 2n, và số chữ số mà các nhà nhỏ góp được. Sau mốc 467, các nhà nhỏ không lấp nổi chỗ hổng. Ở đây $\log_{10}$ là logarit cơ số 10, vì tranh đếm chữ số.](figs/03-vi.svg)

Vậy với mọi $n$ đều có một nhà giữa $n$ và $2n$, và đèn lồng không bao giờ tắt.

![Hình 4. Bức tường khi n = 1000, và số gạch khi không có nhà giữa 1000 và 2000. Chiều cao là số chữ số.](figs/04-vi.svg)

## Giờ thì chiếc đèn lồng biết gì

Định lý này kéo theo mấy hệ quả nhỏ. Số nguyên tố kế tiếp luôn nhỏ hơn hai lần số vừa rồi. Có số nguyên tố một chữ số, hai chữ số, ba chữ số, và bao nhiêu chữ số cũng có, vì từ 1000 ta gặp một nhà trước 2000, từ 10 000 gặp một nhà trước 20 000. Nhà thứ $k$ không nằm xa hơn mốc $2^k$.

Tất cả đều đúng, và đều quá dè dặt. Quãng trống dài nhất trong một triệu mốc đầu bắt đầu ở nhà 492 113, và chỉ 114 bước sau đã có nhà. Đèn lồng lúc ấy có dầu cho 492 113 bước. Oliver hỏi liệu có thể rót ít hơn một chút không. Chẳng hạn rót ở một số chính phương $m^2$, vừa đủ đến số chính phương kế tiếp. Từ 100 đến 121 có năm nhà, từ 121 đến 144 lại có vài nhà, và chưa ai tìm được hai số chính phương liền nhau mà ở giữa không có nhà. Nhưng cũng chưa ai chứng minh được rằng lúc nào cũng có. Đó là **giả thuyết Legendre**, và đến cuối năm 2026 vẫn chưa có lời giải. Bảng kê gạch quá thô đối với câu hỏi này.

![Hình 5. Các nhà giữa những số chính phương đến 144. Khúc nào giữa hai số chính phương cũng có ít nhất hai nhà.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Hai nửa của chứng minh.](figs/06-vi.svg)

Nếu bức tường có một bác thợ xây thì chắc bác sẽ nói thế này:

::: {.verse}
**Bác thợ đọc bảng kê**

| Tường cao sừng sững đó,
| Bác thợ giở bảng kê:
| "Gạch nhỏ góp chút xíu,
| Bốn chú 7 chẳng về.
|
| Gạch vừa mỗi nhà một,
| Xếp mãi chưa tới hiên.
| Cộng hết vào vẫn hổng
| Cả một khúc phía trên.
|
| Thế mà tường vẫn đứng,
| Bóng đổ dài ra sân.
| Hẳn có viên gạch lớn
| Đang nằm chờ đâu gần."
:::

Oliver ngồi xuống đống hành lý ở nhà 631, trông gần như thất vọng. Trong lúc đó bà Tullakarr đặt một cái bát lên xe. Ở mỗi nhà, khi đèn đã đầy thì trong can còn sót một ít dầu, và bà xin lại chỗ dầu ấy: ở nhà 2 được nửa chén, ở nhà 3 một phần ba chén, ở nhà 5 một phần năm chén. Càng xa càng ít. Đi hết cả con đường thì trong bát có bao nhiêu chén?

## Bí mật toán học

> **Định đề Bertrand:** với mọi số nguyên $n\ge1$ có một số nguyên tố $p$ sao cho $n<p\le2n$.
>
> **Với $n<631$:** dây $2,3,5,7,13,23,43,83,163,317,631$.
>
> **Với $n\ge512$:** nếu không có số nguyên tố như thế thì ta có
>
> $$\frac{4^n}{2n}\le\binom{2n}n<(2n)^{\sqrt{2n}}\cdot4^{2n/3},\quad\text{nên}\quad4^{n/3}<(2n)^{1+\sqrt{2n}},$$
>
> và điều này sai.
>
> **Hệ quả:** $p_{k+1}<2p_k$ và $p_k\le2^k$, trong đó $p_k$ là số nguyên tố thứ $k$.

Định đề là một phát biểu xin người đọc cứ thừa nhận. Cái tên ấy còn lại đến nay, dù từ giữa thế kỷ mười chín phát biểu này đã là một định lý. Cách chứng minh ở đây gọi là phản chứng.

Vì sao bất đẳng thức cuối sai với mọi $n\ge512$? Đặt $y=\sqrt{2n}$, khi đó $y\ge32$, rồi lấy logarit hai vế. Bất đẳng thức trở thành $\frac{\log2}3y^2<2(1+y)\log y$. Chia cho $y^2$:

$$\frac{\log2}3<2\Bigl(1+\frac1y\Bigr)\frac{\log y}y.$$

Vế trái là $0{,}231$. Tại $y=32$ vế phải là $0{,}223$, nên bất đẳng thức đã sai ở đó. Khi $y$ lớn hơn, vế phải chỉ có nhỏ đi, vì $1/y$ giảm, và $\frac{\log y}y$ cũng giảm ngay khi $y>e$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $n<p\le2n$ | Đèn lồng có dầu cho $n$ bước | Biết số nguyên tố kế tiếp không quá xa |
| Dây số nguyên tố | Mười một nhà từ 2 đến 631 | Giải quyết mọi trường hợp nhỏ một lượt |
| Phản chứng | Ngôi nhà không có ở đó | Chỉ ra một thứ tồn tại mà không cần tìm thấy |
| Đếm gạch | Bức tường quá cao so với số gạch | Thấy chỗ hổng do một số nguyên tố vắng mặt để lại |
| $4^{n/3}$ so với $(2n)^{1+\sqrt{2n}}$ | Hai đường cong cắt nhau một lần | Biết lý do ấy đúng cho mọi $n$ lớn |

## Thử nghĩ xem

1. Vì sao hai điều này cùng đúng được: có những quãng trống dài tùy ý, và đèn lồng không bao giờ tắt?
2. Nếu không biết rằng các số nguyên tố giữa $\frac23n$ và $n$ vắng mặt trong $\binom{2n}n$ thì vì sao chứng minh sụp đổ?
3. Vì sao biết chắc có một số nguyên tố có đúng 50 chữ số, dù định lý không nêu tên số nào?

::: {.answers}
**Lời giải.** 1. Phải so độ dài của quãng trống với số của mốc mở đầu quãng ấy. Các quãng trống dài ra, nhưng những mốc mở đầu chúng còn lớn nhanh hơn nhiều. 2. Khi ấy các số nguyên tố này cũng có thể góp gạch, và cái nắp phải đậy lên mọi số nguyên tố đến $n$. Nắp sẽ là $4^n$ chứ không phải $4^{2n/3}$. Như thế đã nhiều hơn cả bức tường, và không còn mâu thuẫn nào. 3. Theo định lý, giữa $10^{49}$ và $2\cdot10^{49}$ có một số nguyên tố, mà mọi số ở khoảng đó đều có 50 chữ số. Định lý nói rằng ở đó có một nhà, chứ không nói nhà ấy ở mốc nào.
:::

## Ghi chú lịch sử

**Ba triệu, rồi một chứng minh.** Năm 1845 Joseph Bertrand phát biểu rằng với mọi $n$ lớn hơn 3 có một số nguyên tố giữa $n$ và $2n-2$. Ông đã thử với mọi số dưới ba triệu, nhưng không có chứng minh. Năm 1850 Pafnuty Chebyshev đưa ra chứng minh đầy đủ đầu tiên. Phép thử của Bertrand dừng ở ba triệu, còn chứng minh thì phủ hết mọi số. Dây nhà và bức tường trong truyện này cũng khác nhau như vậy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Joseph Bertrand", MacTutor, và C. Caldwell, "Bertrand's postulate", The PrimePages.*

**Một sinh viên ở Budapest.** Chứng minh có bức tường là của Paul Erdős. Ông tìm ra khi mười tám tuổi, đang là sinh viên ở Budapest, và bài được in năm 1932. Bài báo mở đầu bằng số $\binom{2a}a$, đúng như ở đây. Ông cũng nhắc đến một chứng minh ngắn mà Ramanujan đã công bố năm 1919. Những thứ Erdős cần là số lớn nhất của một hàng, một danh sách những ai có mặt trong đó, và một bảng kê gạch.

*Nguồn: P. Erdős, "Beweis eines Satzes von Tschebyschef", Acta Scientiarum Mathematicarum (Szeged) 5, 1932, và J. J. O'Connor và E. F. Robertson, "Paul Erdős", MacTutor.*
