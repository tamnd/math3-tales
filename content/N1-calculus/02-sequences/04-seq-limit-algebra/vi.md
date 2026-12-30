---
title: Hai con thuyền chung một dây
form: 2
quote: "Đời chiếc tất chỉ có hai cảnh, khô với ướt. Đời tôi thì chạy đi chạy lại giữa hai cảnh ấy."
by: "Bà chủ quán, miệng đang ngậm cái kẹp phơi đồ"
---

Sáng ra bà chủ quán buộc sợi dây vào hai cột buồm, đến trưa thì trên dây đã có hai mươi ba chiếc tất. Tất của hai ban kèn đồng. Vì sao lại lẻ một chiếc thì không vị trưởng bến nào trả lời được.

Sợi dây nối thuyền thư với chiếc thuyền thứ hai, chiếc đã nhận bớt một nửa số thư. Cả hai thuyền vẫn còn xê dịch chút ít dọc bờ kè, tối sau ít hơn tối trước. Chuyện rắc rối nằm ở đấy. Hai cột buồm mà xích lại gần quá thì dây chùng quá thấp, và tất rơi xuống sông. Hai cột mà dạt ra xa quá thì nghe phựt một tiếng, và cả dây tất cũng xuống sông.

"Tôi không cần biết thuyền ở đâu," bà chủ quán nói. "Tôi chỉ cần biết sợi dây sẽ thế nào."

Dây phơi bao giờ cũng hơi võng, nên dài hơn quãng từ cột này đến cột kia một chút. Nhưng tất ướt hay khô là do quãng ấy. Từ đây, hễ nói "sợi dây" là nói **khoảng cách giữa hai cột buồm**.

![Hình 1. Dây phơi căng giữa hai con thuyền. Ta đo khoảng cách từ cột buồm này đến cột buồm kia.](figs/01-vi.svg)

Các buổi tối được đếm từ ngày buộc dây. Bà Palsev đã ghi lại cả hai thuyền, tính bằng mét dọc bờ kè:

$$a_n=14+\frac2n,\qquad b_n=26-\frac3n.$$

| Tối thứ | 1 | 2 | 5 | 10 | 100 |
|---|---|---|---|---|---|
| Thuyền thư | 16 | 15 | 14,4 | 14,2 | 14,02 |
| Thuyền thứ hai | 23 | 24,5 | 25,4 | 25,7 | 25,97 |
| Sợi dây | 7 | 9,5 | 11 | 11,5 | 11,95 |

Thuyền thư đi về 14, thuyền thứ hai đi về 26. Sợi dây có vẻ đi về $26-14=12$. Nhưng bảng chỉ ghi năm buổi tối, còn bà chủ quán hỏi về mọi buổi tối.

## Mỗi thuyền một nửa

Bà sẵn sàng chơi trò cược của quán. Sợi dây 12 mét được phép sai 10 xentimét, không hơn. Từ tối nào thì chắc chắn được như vậy?

Alice không tính sợi dây. Cô bé đến từng thuyền và xin mỗi thuyền một nửa: "Thuyền có giữ được cách chỗ của mình dưới 5 xentimét không?" Thuyền nào cũng có giới hạn, nên thuyền nào cũng phải trả lời. Thuyền thư lệch khỏi chỗ của mình $\frac2n$ mét, và số này nhỏ hơn 0,05 từ tối 41 trở đi. Thuyền thứ hai lệch $\frac3n$ mét, và số này nhỏ hơn 0,05 từ tối 61 trở đi. Truyện trước đã dạy ta dùng ngày muộn hơn trong hai ngày. Từ tối 61 trở đi, cả hai lời hứa đều giữ được.

Thế thì sợi dây cũng ổn. Trường hợp xấu nhất là một cột buồm lệch gần 5 xentimét về một phía, còn cột kia lệch gần 5 xentimét về phía ngược lại. Cộng lại vẫn chưa đến 10.

![Hình 2. Hai con thuyền và sợi dây ở giữa. Khi cả hai cột buồm đã vào trong dải hẹp của mình, chiều dài sợi dây gần như không đổi.](figs/02-vi.svg)

Nếu bà chủ quán đòi 1 xentimét, mỗi thuyền nhận nửa xentimét. Nếu bà nêu $\varepsilon$, mỗi thuyền nhận $\frac\varepsilon2$. Thuyền nào cũng trả lời được mọi con số, nên cũng trả lời được con số này.

![Hình 3. Sai số cho phép được đem chia: mỗi thuyền một nửa. Kể từ ngày muộn hơn trong hai ngày, sợi dây giữ đúng lời hứa.](figs/03-vi.svg)

Còn nếu tính thẳng sợi dây thì sai số là $\frac5n$, và chỉ cần đến tối 51. Vậy cách của Alice chưa tìm ra tối sớm nhất. Nhưng cô bé chỉ dùng một điều là thuyền nào cũng có giới hạn, còn công thức cụ thể ra sao thì không quan trọng. Vì thế kết quả đúng cho mọi cặp thuyền, và ta không bao giờ phải làm lại nữa:

$$\lim(b_n-a_n)=\lim b_n-\lim a_n,\qquad\lim(a_n+b_n)=\lim a_n+\lim b_n.$$

Có ba thuyền thì mỗi thuyền nhận một phần ba. Chỉ cần số thuyền cố định. Giả sử ngày 1 có một thuyền, ngày 2 có hai thuyền, ngày $n$ có $n$ thuyền, và mỗi thuyền lệch $\frac1n$ mét. Khi đó độ lệch của từng thuyền dần tới 0, nhưng cộng tất cả lại thì ngày nào cũng là $n\cdot\frac1n=1$ mét.

::: {.verse}
**Dây phơi**

| Tất rằng: "Dây chỉ được chùng
| Mười phân, hơn nữa là cùng xuống sông."
| Hai thuyền nghe thế bằng lòng:
| "Mỗi bên năm nhé, chia xong, chẳng phiền."
|
| Hai thuyền giữ đúng lời nguyền,
| Hăm ba chiếc tất nằm yên trên dây.
| Đếm xuôi đếm ngược cả ngày,
| Vẫn thừa một chiếc, chẳng hay của ai.
:::

## Tấm bạt

Thư từ cũng sợ nước như tất, nên người ta căng một tấm bạt che số thư trên chiếc thuyền thứ hai. Tấm bạt là hình chữ nhật, căng trên mấy cây sào còn đang được dời chỗ. Cuối cùng bạt sẽ rộng 2 mét và dài 1,5 mét, tức là 3 mét vuông. Còn hôm nay bạt vẫn quá lớn, rộng 2,3 mét và dài 1,7 mét. Trong các hình, chiều rộng đi từ trái sang phải, chiều dài đi từ dưới lên trên.

Oliver tính nhẩm sai số. Chiều rộng sai 0,3 và chiều dài sai 0,2, vậy diện tích sai $0{,}3\cdot0{,}2=0{,}06$ mét vuông. Chẳng đáng là bao. Rồi cậu nhân $2{,}3\cdot1{,}7=3{,}91$. Diện tích sai những 0,91.

Bấy nhiêu diện tích ở đâu chui ra? Phải vẽ ra mới thấy. So với tấm bạt khi đã căng xong, tấm bạt hôm nay thừa ra hai **dải mép**, một dải ở trên và một dải ở bên cạnh.

![Hình 4. Tấm bạt hôm nay và tấm bạt khi đã căng xong. Sai số là hai dải mép dài. Riêng cái góc thì chỉ có 0,06.](figs/04-vi.svg)

Dải 1, ở mép trên, rộng 2,3 và dài 0,2. Dải 2, ở mép bên, rộng 0,3 và dài 1,5. Bây giờ ta đặt chữ cho các con số. Chiều rộng hôm nay là $a_n=2{,}3$, lúc căng xong là $a=2$. Chiều dài hôm nay là $b_n=1{,}7$, lúc căng xong là $b=1{,}5$. Khi đó

$$a_nb_n-ab=a_n(b_n-b)+b(a_n-a),$$

$$3{,}91-3=2{,}3\cdot0{,}2+1{,}5\cdot0{,}3=0{,}46+0{,}45=0{,}91.$$

Rồi người ta dời dần mấy cây sào, để $a_n$ đi về $a$ và $b_n$ đi về $b$. Hai dải mép có biến mất không? Dải 2 có chiều dài cố định là $b$, còn chiều rộng co về 0, nên sẽ mất dần. Dải 1 thì khó hơn. Chiều dài của dải co về 0, nhưng chiều rộng $a_n$ lại thay đổi từng ngày. Liệu chiều rộng có lớn nhanh đến mức dải ấy chẳng bao giờ nhỏ đi không?

Tấm thảm của truyện trước giúp ta ở chỗ này. Dãy có giới hạn thì bị chặn, nên $a_n$ mãi mãi nhỏ hơn một con số cố định nào đó, chẳng hạn 5 mét. Khi ấy diện tích dải 1 không quá 5 lần chiều dài của dải. Ai muốn diện tích dưới 0,01 thì chờ đến khi chiều dài dưới $\frac{0{,}01}{5}=0{,}002$, và ngày ấy sẽ đến, vì chiều dài dần tới 0. Vậy diện tích tấm bạt mỗi ngày đi về diện tích lúc căng xong:

$$\lim(a_nb_n)=\lim a_n\cdot\lim b_n.$$

Không có tấm thảm thì hỏng. Hãy lấy một dải dài $n$ mét và rộng $\frac1n$ mét. Dải mỏng đến mức nào cũng được, mà ngày nào diện tích cũng bằng 1.

![Hình 5. Những dải mỗi lúc một mỏng hơn và dài hơn. Chiều rộng dần tới 0, chiều dài không bị chặn, và diện tích vẫn là 1.](figs/05-vi.svg)

## Chia nồi súp

Bữa trưa có 12 lít súp. Cái muôi múc được $b_n$ lít, vì ông đầu bếp vẫn còn đang gõ lại cho đúng cỡ. Muôi nửa lít thì được $\frac{12}{0{,}5}=24$ suất. Muôi nhỏ hơn một chút, 0,4 lít, thì được 30 suất.

Nhưng nếu cái muôi co dần về 0 thì số suất chạy đi mất hút. Với muôi 0,01 lít sẽ có 1200 suất, và mỗi vị khách được một cái thìa hơi ướt.

![Hình 6. 12 lít súp chia được bao nhiêu suất. Quanh 0,5 lít đường cong đi êm. Gần 0, đường cong vọt ra khỏi hình.](figs/06-vi.svg)

Kết quả của phép chia gọi là **thương**. Với thương thì có một điều kiện: giới hạn của mẫu số phải **khác 0**. Có điều kiện ấy rồi, mẫu số sẽ tự tránh xa số 0. Nếu $b_n$ đi về 0,5 thì từ một ngày nào đó $b_n$ cách 0,5 dưới 0,25, tức là lớn hơn 0,25.

Khi ấy cái muôi sai một chút thì $\frac1{b_n}$ cũng chỉ sai một chút, vì

$$\frac1{b_n}-\frac1{0{,}5}=\frac{0{,}5-b_n}{0{,}5\,b_n},$$

mà mẫu số ở vế phải luôn lớn hơn $0{,}5\cdot0{,}25=0{,}125$. Vậy sai số của $\frac1{b_n}$ không quá 8 lần sai số của cái muôi, và cũng dần tới 0. Chia cho $b_n$ tức là nhân với $\frac1{b_n}$, mà phép nhân thì ta đã biết làm. Do đó

$$\lim\frac{a_n}{b_n}=\frac{\lim a_n}{\lim b_n},\qquad\text{nếu }\lim b_n\ne0.$$

## Nhờ thế ta được gì

Có những quy tắc này rồi, phần lớn trường hợp ta khỏi cần đến tấm thẻ cược. Trong giấy tờ của bà Palsev có một dãy trông rất khó chịu:

$$c_n=\frac{3n^2+n}{n^2+5}.$$

Cả tử số lẫn mẫu số đều lớn lên mãi, không bị chặn, nên chưa thể dùng ngay quy tắc chia. Bà Palsev chia cả tử lẫn mẫu cho $n^2$, và phân số không đổi:

$$c_n=\frac{3+\frac1n}{1+\frac5{n^2}}.$$

Bây giờ thứ gì cũng có giới hạn. Phân số $\frac1n$ dần tới 0. Theo quy tắc nhân, $\frac5{n^2}=5\cdot\frac1n\cdot\frac1n$ cũng dần tới 0. Vậy tử số đi về 3, mẫu số đi về 1, mà 1 thì khác 0. Dãy đi về $\frac31=3$.

| $n$ | 1 | 10 | 100 | 1000 |
|---|---|---|---|---|
| $c_n$, làm tròn | 0,67 | 2,952 | 3,0085 | 3,001 |

Ở đây không thấy $\varepsilon$, cũng không thấy $N$. Ta đã dùng hai chữ ấy một lần để chứng minh các quy tắc, và một lần là đủ.

## Quy tắc chỉ đọc theo một chiều

Sang tuần sau, tối nào cũng có một chiếc tàu hơi nước đi qua, làm cả hai thuyền chao theo sóng. Thuyền thư nhảy qua nhảy lại giữa mét 12 và mét 16, thuyền thứ hai giữa mét 24 và mét 28, cùng một nhịp. Oliver nhìn sợi dây. Lần nào cũng đúng 12 mét.

![Hình 7. Cả hai thuyền đều nhảy, mà lần nào sợi dây cũng dài 12 mét. Sợi dây có giới hạn, còn hai thuyền thì không.](figs/07-vi.svg)

Vậy dây nằm yên chưa chứng tỏ thuyền nằm yên. Quy tắc nói rằng: **nếu** cả hai phần có giới hạn thì tổng của chúng có giới hạn. Quy tắc không nói gì về chiều ngược lại. Trước khi viết $\lim a_n+\lim b_n$, phải biết chắc hai giới hạn ấy tồn tại. Nếu không thì tổng ấy chẳng có nghĩa gì.

## Con đường đã đi

![Hình 8. Từ một nửa sai số đến các quy tắc tính giới hạn.](figs/08-vi.svg)

Thuyền nào cũng lắng dần về một chỗ thì sợi dây cũng vậy, vì sai số cho phép có thể đem chia. Phép nhân cũng dùng được, vì dãy có giới hạn thì không thể chạy mất. Phép chia dùng được khi mẫu số không đi về 0.

Đến tối, sương xuống. Sương dày đến nỗi Oliver không nhìn thấy cái thìa mình vừa rửa xong. Đâu đó ngoài kia, thuyền thư đang ngược luồng, không đèn đóm, ở giữa hai chiếc thuyền khác. Các quy tắc trong truyện này cần biết giới hạn của từng phần, mà về một con thuyền không ai trông thấy thì chẳng ai nói được điều gì. Hay là vẫn nói được?

## Bí mật toán học

> Cho $a_n\to a$ và $b_n\to b$, và cho $c$ là một số cố định. Khi đó
>
> $$a_n+b_n\to a+b,\qquad a_n-b_n\to a-b,$$
>
> $$c\,a_n\to c\,a,\qquad a_nb_n\to ab,$$
>
> $$\frac{a_n}{b_n}\to\frac ab,\qquad\text{nếu }b\ne0\text{ và }b_n\ne0\text{ với mọi }n.$$

Quy tắc cho $c\,a_n$ là quy tắc nhân với một cạnh không bao giờ đổi. Điều kiện "$b_n\ne0$ với mọi $n$" có mặt vì thương nào cũng phải tính được. Khi $b\ne0$ thì chỉ hữu hạn số $b_n$ có thể bằng 0, như với cái muôi. Ta bỏ những số ấy ra, và giới hạn không đổi.

Cách đọc ký hiệu: $a_n\to a$ cùng nghĩa với $\lim a_n=a$. Chữ $a$ không có số nhỏ bên dưới là giới hạn, một số cố định. Dấu $\ne$ đọc là "khác".

**Chứng minh cho tổng.** Cho $\varepsilon>0$. Từ một $N_1$ nào đó trở đi, $|a_n-a|<\frac\varepsilon2$. Từ một $N_2$ nào đó trở đi, $|b_n-b|<\frac\varepsilon2$. Kể từ số lớn hơn trong hai số ấy,

$$|(a_n+b_n)-(a+b)|\le|a_n-a|+|b_n-b|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.$$

**Chứng minh cho tích.** Dãy $(a_n)$ bị chặn, nên $|a_n|\le B$ với một số $B>0$. Hai dải mép cho ta

$$|a_nb_n-ab|\le B\,|b_n-b|+|b|\,|a_n-a|.$$

Từ một ngày nào đó trở đi, $|b_n-b|<\frac{\varepsilon}{2B}$ và $|a_n-a|<\frac{\varepsilon}{2|b|+1}$. Khi đó dải nào cũng nhỏ hơn $\frac\varepsilon2$. Số $1$ dưới mẫu có mặt chỉ vì $b$ có thể bằng 0, mà không ai chia được cho 0.

**Thương.** Chỉ cần xét $\frac1{b_n}$, vì $\frac{a_n}{b_n}=a_n\cdot\frac1{b_n}$. Từ một ngày nào đó trở đi $|b_n|>\frac{|b|}2$, và khi ấy

$$\left|\frac1{b_n}-\frac1b\right|=\frac{|b_n-b|}{|b_n|\,|b|}\le\frac{2}{|b|^2}\,|b_n-b|.$$

Thừa số đứng trước là một số cố định, nên cả vế phải dần tới 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn của tổng và hiệu | Mỗi thuyền một nửa sai số | Tính từng phần một |
| Giới hạn của tích | Hai dải mép của tấm bạt | Thấy sai số của một tích nằm ở đâu |
| Tấm thảm trong phép nhân | Dải dài $n$ và rộng $\frac1n$ | Biết vì sao cả hai giới hạn phải tồn tại |
| Giới hạn của thương | Cái muôi không được co về 0 | Xem mẫu số trước đã |
| Chia cho lũy thừa cao nhất | $\frac{3+1/n}{1+5/n^2}$ | Đổi một phân số có tử và mẫu lớn mãi thành những phần có giới hạn |
| Chỉ một chiều | Hai thuyền nhảy mà dây vẫn yên | Khỏi tách một giới hạn ra những phần không có |

## Thử nghĩ xem

1. Sợi dây đi về 12 và thuyền thư đi về 14. Thuyền thứ hai có chắc chắn có giới hạn không?
2. Dãy $\frac{5n+1}{n^2}$ đi về đâu? Còn với $\frac{n^2}{5n+1}$, phép thử của truyện trước cho biết điều gì?
3. Oliver tách $n\cdot\frac1n$ thành "giới hạn của $n$ nhân với 0, vậy bằng 0". Sai ở đâu?

::: {.answers}
**Lời giải.** 1. Có. Thuyền thứ hai bằng thuyền thư cộng với sợi dây, $b_n=a_n+(b_n-a_n)$. Cả hai phần có giới hạn nên tổng có giới hạn: $14+12=26$. 2. Chia cho $n^2$: $\frac{5/n+1/n^2}{1}\to\frac01=0$. Phân số kia không bị chặn: vì $5n+1\le6n$ nên phân số ấy ít nhất là $\frac n6$. Vậy dãy đó không có giới hạn. 3. Dãy $n$ không có giới hạn, nên không được dùng quy tắc nhân. Kết quả đúng là 1, vì số hạng nào cũng bằng 1.
:::

## Ghi chú lịch sử

**Người họ hàng giàu có và một giải thưởng.** Simon Lhuilier sinh ở Geneva năm 1750. Một người họ hàng hứa để lại cho ông cả một gia tài nếu ông chịu theo nghề trong nhà thờ. Ông từ chối, vì ông muốn làm toán. Về sau ông làm gia sư ở Ba Lan. Năm 1784, Viện Hàn lâm ở Berlin treo giải cho một lý thuyết rõ ràng về vô hạn trong toán học, và Lhuilier đoạt giải. Bài luận của ông được in năm 1786. Trong đó, ở trang 31, có ký hiệu "lim." với một dấu chấm phía sau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Simon Antoine Jean Lhuilier", và J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive, University of St Andrews.*
