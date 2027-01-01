---
title: Một nắm xúc xắc
form: 2
quote: "Tôi chẳng có ý kiến gì về canh. Tôi chỉ có sáu mặt."
by: "Viên xúc xắc trong túi Oliver"
---

Mùa thu trước, bác Gilmirk nấu hai nồi canh to rồi múc ra đầy một trăm cái hũ. Mỗi hũ được vài muôi từ nồi thứ nhất, vài muôi từ nồi thứ hai, tiện tay thế nào thì múc thế ấy. Giờ các hũ đứng trên kệ trong buồng báo hiệu, và bác phải viết nhãn. Nhưng hai nồi ngày ấy có những gì? Bác quên mất rồi, mà hũ không nhãn thì chẳng nói cho ai biết điều gì.

Trong hũ có gì thì có thể đem cân: bao nhiêu phần cà rốt, bao nhiêu phần đậu, bao nhiêu phần hành, rồi bốn mươi thứ nữa. Mỗi hũ là một cột số, một trăm hũ là một tấm bảng một trăm cột. Cân đủ một trăm lần thì bác Gilmirk chẳng muốn chút nào. Nhưng mọi cột của bảng đều là tổ hợp của đúng hai cột số: cột ghi thành phần của nồi 1 và cột ghi thành phần của nồi 2. Vậy bảng có hạng $2$, và các cột sinh ra một mặt phẳng. Chỉ cần hai mũi tên tốt trong mặt phẳng ấy là đủ để tả mỗi hũ bằng hai con số. Nhưng hai mũi tên nào?

## Lấy hai cái hũ là dại

Alice định lấy hai hũ trên kệ xuống mà cân. Nếu hai cột của chúng không phải bội của nhau thì chúng sinh ra mặt phẳng, điều này ta biết từ Chương 1. Nhưng bác Gilmirk nhớ ra rằng hôm ấy càng về cuối bác càng lười. Có khi $99$ hũ chỉ toàn canh nồi thứ nhất, và đúng một hũ là từ nồi thứ hai. Khi ấy lấy bừa hai hũ thì xác suất gặp được cái hũ lẻ loi kia là $\frac2{100}$. Còn lại thì ta biết được một nồi và cứ tưởng chẳng có nồi nào khác.

Phải có một mẫu thử mà hũ nào cũng góp phần. Vậy thì lấy một cái bát to, mỗi hũ múc vào một ít. Một ít là bao nhiêu? Oliver lôi mấy viên xúc xắc trong túi ra. Ứng với mỗi hũ cậu gieo một viên, được mấy chấm thì múc bấy nhiêu thìa.

![Hình 1. Một bát là tổ hợp của mọi hũ. Với mỗi hũ, một viên xúc xắc bảo phải múc mấy thìa.](figs/01-vi.svg)

Để xem chuyện gì xảy ra, trước hết ba bác cháu lấy sáu hũ mà bác Gilmirk còn nhớ số muôi. Một muôi nồi thứ nhất có $1$ phần cà rốt, $0$ phần đậu và $2$ phần hành, một muôi nồi thứ hai có $0$, $1$ và $1$.

| Hũ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Số muôi từ nồi 1 | 1 | 0 | 1 | 2 | 1 | 3 |
| Số muôi từ nồi 2 | 0 | 1 | 1 | 1 | 2 | 1 |
| Xúc xắc cho bát thứ nhất | 4 | 3 | 2 | 1 | 1 | 1 |

Trong bát lúc này có $4\cdot1+2\cdot1+1\cdot2+1\cdot1+1\cdot3=12$ lần nồi thứ nhất và $3+2+1+2+1=9$ lần nồi thứ hai. Tính ra là $12$ phần cà rốt, $9$ phần đậu và $2\cdot12+9=33$ phần hành. Một bát là một mũi tên. Muốn có mặt phẳng thì phải có bát thứ hai.

## Hai lần cùng một món canh

Oliver gieo lại: $1,2,1,3,4,4$. Cậu cân bát thứ hai và tái mặt. Bát có $24$ phần cà rốt, $18$ phần đậu và $66$ phần hành. Đúng y bát thứ nhất, nhân đôi! Hai lần gieo khác nhau mà chỉ ra một món canh.

Alice tính xem chuyện này hay xảy ra đến đâu. Gieo sáu viên thì có $6^6=46\,656$ kết quả, và một chương trình nhỏ duyệt được hết mọi cặp. Xác suất để hai bát là bội của nhau vào khoảng $0{,}007$, tức là chừng $144$ lần mới có một. Vậy là hiếm, nhưng vẫn có thể, và hôm nay thì trúng. Với một trăm hũ của bác Gilmirk lười, chuyện ấy còn hiếm hơn, khoảng ba lần trong một nghìn. So thử với cách lấy hai hũ: trăm lần thì hỏng tới $98$.

Chữa thì chỉ tốn thêm một bát. Lần gieo thứ ba được $1,6,2,1,5,1$, cho $13$ lần nồi thứ nhất và $20$ lần nồi thứ hai, tức là $13$, $20$ và $46$ phần. Bát này không phải bội của bát thứ nhất. Thế là hai bạn có hai mũi tên trong mặt phẳng, và có chúng là có cả mặt phẳng.

Có rồi thì làm gì? Alice tìm một quy tắc đúng cho cả hai bát: hành $=a\cdot$ cà rốt $+\,b\cdot$ đậu.

$$12a+9b=33,\qquad13a+20b=46.$$

Nghiệm duy nhất là $a=2$, $b=1$. Vậy trong mọi tổ hợp của hai bát, số phần hành bằng hai lần cà rốt cộng một lần đậu. Nếu hai bát sinh ra mặt phẳng thì điều này đúng với từng hũ trên kệ. Khi ấy chỉ cần cân cà rốt và đậu trong mỗi hũ là tính ra được hành. Hai con số của mỗi hũ là thế.

Còn hai nồi ngày ấy có những gì thì mặt phẳng không nói. Nhiều cặp mũi tên khác cũng sinh ra đúng mặt phẳng này, và cặp nào cũng có thể là hai nồi canh. Nhưng viết nhãn thì chẳng ai cần biết điều ấy.

![Hình 2. Mỗi bát có bao nhiêu từ hai nồi. Bát thứ nhất và bát thứ hai nằm trên một đường thẳng qua 0, bát thứ ba thì không.](figs/02-vi.svg)

Xúc xắc chỉ có sáu mặt, vì thế mới có những lần trùng như vậy. Khi làm thật, người ta dùng **số phân phối chuẩn**, tức là số ngẫu nhiên theo đường cong hình chuông: số nào cũng có thể ra, những số gần $0$ ra nhiều nhất, và không một giá trị cụ thể nào có xác suất lớn hơn $0$. Một nửa trong số đó là số âm. Chẳng ai múc nổi $-0{,}7$ thìa vào bát, nhưng trên giấy thì bớt đi $0{,}7$ lần một cột là được. Vậy từ đây, các bát là tổ hợp của các cột số trên giấy. Khi đã có bát thứ nhất, bát thứ hai chỉ là bội của nó nếu các số của nó rơi đúng vào một đường thẳng trong mặt phẳng. Đường thẳng không có diện tích, nên xác suất rơi trúng là $0$. Cứ thế mà suy ra trường hợp chung: nếu bảng có hạng $k$ thì $k$ bát trộn bằng số phân phối chuẩn sinh ra không gian của mọi cột, với xác suất $1$.

::: {.verse}
**Bát canh ngẫu nhiên**

| Xúc xắc lăn mấy chấm,
| Múc đúng bấy nhiêu thìa.
| Chẳng nếm, chẳng chọn lựa,
| Hũ này rồi hũ kia.
|
| Một bát: một đường thẳng,
| Hai bát: mặt phẳng rồi.
| Lỡ hai bát một vị,
| Lại gieo thêm lượt thôi.
:::

## Ai gài bẫy được xúc xắc?

Giáo sư Abel, nãy giờ vẫn nếm canh, lên tiếng phản đối. Xác suất của cái gì mới được? Các hũ có ai xếp ngẫu nhiên lên kệ đâu. Có người đã múc canh vào đó, biết đâu lại còn có ý xấu.

Đúng thế, bác Gilmirk nói. Nhưng ai muốn gài bẫy thì phải múc canh vào hũ trước, còn xúc xắc gieo sau. Với quy tắc "lấy hũ $1$ và hũ $2$" thì có một cái kệ làm cho nó lúc nào cũng thất bại. Với xúc xắc thì không có cái kệ nào như thế. Kệ nào cũng vậy, ai bày ra thế nào cũng vậy, xúc xắc rất ít khi thất bại. Sự ngẫu nhiên nằm trong cách làm, không nằm trong các hũ.

Nhưng ít khi không phải là không bao giờ. Kết quả đúng với xác suất cao, xúc xắc chỉ hứa có vậy. Cho nên phải kiểm tra được.

## Cái bát chỉ để thử

Kiểm tra thế này. Quy tắc nói: hành bằng hai lần cà rốt cộng một lần đậu. Oliver trộn thêm một bát, bát này chưa hề dùng để tìm ra quy tắc. Cậu gieo được $3,6,1,4,2,5$, và trong bát có $29$ phần cà rốt, $20$ phần đậu, $78$ phần hành. Mà $2\cdot29+20=78$. Không dư chút nào.

Vì sao một cái bát lại nói được về mọi cái hũ? Cứ cho là quy tắc sai với một hũ nào đó, mỗi thìa từ hũ ấy làm lệch đi $m\ne0$. Giữ nguyên xúc xắc của mọi hũ khác. Mỗi mặt của riêng viên này cộng vào sai số của bát một bội khác nhau của $m$. Vậy trong sáu mặt, nhiều nhất một mặt làm sai số đúng bằng $0$. Quy tắc sai lọt qua lần thử với xác suất nhiều nhất là $\frac16$, dù các hũ khác chứa gì đi nữa. Với năm bát thử như thế, xác suất nhiều nhất là $\left(\frac16\right)^5=\frac1{7776}$. Với số phân phối chuẩn thì một bát là đủ, với xác suất $1$, miễn là tính chính xác.

![Hình 3. Một hũ không theo quy tắc. Mọi xúc xắc khác đứng yên, riêng viên này lần lượt ra đủ sáu mặt. Nhiều nhất một mặt che được chỗ sai.](figs/03-vi.svg)

| Lấy gì | Có thể thất bại | Một bát thử cùng kiểu phát hiện ra |
|---|---|---|
| Hũ $1$ và hũ $2$ | Gặp vài cái kệ thì lần nào cũng thất bại | Trộn bằng xúc xắc: xác suất ít nhất $\frac56$ |
| Hai bát với xúc xắc | Với kệ nào cũng ít khi thất bại | Xác suất ít nhất $\frac56$ |
| Hai bát với số phân phối chuẩn | Xác suất $0$ | Xác suất $1$ |

Thử mà thấy sai thì gieo lại. Với hai cái hũ thì gieo lại cũng vô ích: ngày mai hũ $1$ và hũ $2$ vẫn là hai hũ ấy.

Với một bảng có bao nhiêu hàng cũng được, phép thử làm như sau. Từ các bát, như ở truyện trước, ta dựng những mũi tên $\mathbf q_1,\dots,\mathbf q_\ell$ dài $1$ và vuông góc với nhau, rồi xếp chúng thành các cột của $Q$. Khi ấy $QQ^{\mathsf T}$ đưa mỗi cột về cái bóng của nó trong không gian của chúng. Ta trộn một bát mới $\mathbf y$ rồi nhìn phần dư $\mathbf y-QQ^{\mathsf T}\mathbf y$. Nếu nó lớn thì còn thiếu cái gì đó, và ta cho bát mới vào cùng các bát cũ.

![Hình 4. Phép thử cho một bảng bất kỳ. Phần dư là phần nhô ra khỏi không gian của các bát cũ.](figs/04-vi.svg)

## Bụi trong hũ

Hũ thật thì không sạch như thế. Muôi nhỏ giọt, bụi rơi vào, cái cân thì làm tròn. Nói cho chặt chẽ, khi ấy bảng có hạng đầy đủ, và hai mũi tên không còn đủ nữa. Ta tới gần được đến đâu? Các giá trị kỳ dị $\sigma_1\ge\sigma_2\ge\cdots$ của một bảng cho biết nó kéo dài bao nhiêu theo những phương mạnh nhất. Chương 13 của A1 đã chỉ ra: nếu chỉ được giữ $k$ mũi tên thì cách chọn tốt nhất để lại sai số $\sigma_{k+1}$, giá trị kỳ dị đầu tiên bị bỏ mất. Nhưng muốn tìm ra cách chọn tốt nhất ấy thì phải cày hết cả bảng. Thêm vài bát ngoài số $k$ thì gieo ngẫu nhiên cũng tới gần mức ấy, mà đỡ công hơn nhiều.

Alice lấy một bảng lớn có các giá trị kỳ dị giảm chậm, số sau bằng $0{,}85$ số trước. Cô muốn $k=10$ mũi tên. Với mỗi số bát thêm, cô lấy số phân phối chuẩn hai mươi lần rồi tính trung bình của sai số, dùng $\sigma_{11}$ làm đơn vị.

| Số bát thêm | Sai số trung bình | Khi thêm một lượt | Tốt nhất với ngần ấy mũi tên |
|---:|---:|---:|---:|
| 0 | 2,27 | 1,25 | 1 |
| 2 | 1,68 | 0,92 | 0,72 |
| 5 | 1,28 | 0,54 | 0,44 |
| 10 | 0,66 | 0,25 | 0,20 |

![Hình 5. Sai số trung bình của các bát. Đơn vị là sai số nhỏ nhất mà mười mũi tên có thể đạt.](figs/05-vi.svg)

Không thêm bát nào thì sai số lớn hơn hai lần sai số tốt nhất một chút. Thêm mười bát thì nó nhỏ hơn $1$, nhưng lúc ấy ta đang so hai mươi mũi tên với mười mũi tên tốt nhất; hai mươi mũi tên tốt nhất thì đạt $0{,}20$. Halko, Martinsson và Tropp đã chứng minh sai số trung bình lớn nhất có thể là bao nhiêu. Với $k=10$ và mười bát thêm, chặn trên của họ cho bảng này là $4{,}4\,\sigma_{11}$, nên Alice còn ở dưới mức ấy khá xa. Công thức của họ thì ta tạm tin, nó nằm trong khung bên dưới.

Cột "thêm một lượt" nhờ đến phương pháp lũy thừa. Ta cho các bát quay về rồi chạy qua bảng thêm một lần, tức là trộn bằng $AA^{\mathsf T}A$ thay cho $A$. Làm thế phải đọc cả bảng thêm hai lượt. Các giá trị kỳ dị của nó là $\sigma_j^3$, nên so với số lớn thì số nhỏ càng nhỏ hẳn đi, và bụi hầu như không còn góp phần vào các bát.

Đến tối, cả trăm cái hũ đã có nhãn: cà rốt, đậu và khá nhiều hành. Tờ báo của Giáo sư Abel đã đọc đến trang cuối. Rồi chuông reo, và trong giếng, sợi cáp bắt đầu chạy. Thang máy đang đi lên, và lần này nó không chất đầy bánh xe với ốc vít. Trong đó còn đủ chỗ cho hai đứa trẻ và một vị giáo sư. Đi lên trên kia rồi thì tất cả những điều này còn lại gì?

## Con đường đã đi

![Hình 6. Đường đi của truyện. Hàng trên tìm ra các mũi tên, hàng dưới giúp ta yên tâm về chúng.](figs/06-vi.svg)

Ai chọn hai cái hũ thì có thể bị cái kệ đánh lừa. Ai trộn ngẫu nhiên mọi hũ thì không, trừ những lần hiếm hoi mà chỉ xúc xắc quyết định. Một bát mới cho biết có gặp phải lần như thế hay không. Còn nếu các hũ chỉ gần nằm trong một mặt phẳng thì vài bát thêm đưa sai số về sát mức tốt nhất.

::: {.verse}
**Trước khi tin xúc xắc**

| Gieo xong chớ vội tin ngay,
| Trộn thêm một bát, bát này để so.
| Còn dư vị lạ, đừng lo,
| Góp vào bát cũ, thử cho tỏ tường.
| Bao giờ hết vị lạ thường
| Thì ta dán nhãn, lên đường thảnh thơi.
:::

## Bí mật toán học

> **Hạng đúng bằng $k$.** Cho $A$ là ma trận cỡ $m\times n$ có hạng $k$, và $\Omega$ là ma trận cỡ $n\times k$ có các phần tử là những số phân phối chuẩn độc lập. Khi đó với xác suất $1$, các cột của $A\Omega$ sinh ra không gian cột của $A$.
>
> **Hạng gần bằng $k$.** Lấy $\Omega$ có $k+p$ cột, trong đó $p\ge2$ cột là thêm, và cho các cột của $Q$ là một cơ sở trực chuẩn của không gian sinh bởi $A\Omega$. Khi đó trung bình của sai số $\lVert A-QQ^{\mathsf T}A\rVert$ nhiều nhất là
>
> $$\Bigl(1+\sqrt{\tfrac k{p-1}}\Bigr)\sigma_{k+1}+\frac{e\sqrt{k+p}}p\Bigl(\sum_{j>k}\sigma_j^2\Bigr)^{1/2}.$$
>
> **Phép thử.** Nếu $QQ^{\mathsf T}A\ne A$, và $\boldsymbol\omega$ là một cột mới gồm các số phân phối chuẩn độc lập, thì $A\boldsymbol\omega-QQ^{\mathsf T}A\boldsymbol\omega\ne\mathbf 0$ với xác suất $1$.

Mỗi cột của $\Omega$ (đọc là "ô-mê-ga") là bộ số dùng để trộn một bát, nên $A\Omega$ chứa các bát. Sai số là mức kéo dài lớn nhất của $A-QQ^{\mathsf T}A$. Chữ $e$ là số $2{,}718\ldots$ Khẳng định thứ nhất không cần $A$ phải tốt hay xấu: xác suất chỉ đến từ $\Omega$. Nó không nói rằng kết quả chắc chắn đúng. Trong thực tế ta tính có làm tròn, nên ta hỏi xem phần dư trong phép thử có nhỏ không, và thử vài lần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A\Omega$ | Mỗi hũ múc một ít | Nghe mọi cột cùng một lúc |
| Xác suất $1$ | Một điểm phải rơi trúng một đường thẳng | Biết rằng $k$ bát là đủ |
| Ngẫu nhiên trong cách làm | Xúc xắc gieo sau khi hũ đã đầy | Không cái kệ nào là bẫy |
| Thử bằng $\boldsymbol\omega$ mới | Cái bát chỉ để thử | Có lý do để tin kết quả |
| Bát thêm | Mười bát nữa để đối phó với bụi | Tới gần $\sigma_{k+1}$ |

Người ta thu nhỏ những bảng lớn bằng cách này: một triệu bức ảnh, nhiệt độ của năm mươi năm, hay ai đã mua những gì. Chỉ cần đọc cả bảng vài lượt.

## Thử nghĩ xem

1. Một bảng có $10^6$ hàng, $10^4$ cột và hạng $30$. Cần bao nhiêu bát trộn bằng số phân phối chuẩn? Phải lưu bao nhiêu con số cho các bát, so với cả bảng?
2. Có người gieo một viên xúc xắc đúng một lần rồi dùng số ấy cho mọi hũ, đến bát thứ hai lại làm y như vậy. Hỏng ở đâu?
3. Bốn bát thử trộn bằng xúc xắc đều không dư gì. Một người bạn bảo: "Thế là quy tắc được chứng minh rồi." Bạn trả lời thế nào, và với con số nào?

::: {.answers}
**Lời giải.** 1. Ba mươi bát là đủ, với xác suất $1$. Chúng có $30\cdot10^6$ con số thay cho $10^{10}$, tức là $0{,}3$ phần trăm. 2. Trong mỗi bát, hũ nào cũng góp số thìa như nhau, nên cả hai bát đều là bội của tổng mọi cột. Chúng luôn nằm trên một đường thẳng. Mỗi hũ trong mỗi bát phải có lần gieo riêng. 3. Chưa phải là chứng minh. Nhưng một quy tắc sai chỉ lọt qua bốn bát thử với xác suất nhiều nhất là $\left(\frac16\right)^4=\frac1{1296}$. Nếu người bạn kia thấy chưa đủ thì cứ trộn bát thứ năm.
:::

## Ghi chú lịch sử

**Sự ngẫu nhiên mang tiếng xấu.** Trong công trình năm 2011, Nathan Halko, Per-Gunnar Martinsson và Joel Tropp viết rằng nhiều người làm nghề tính toán coi sự ngẫu nhiên là phương kế cuối cùng, chỉ dùng khi tuyệt vọng. Theo họ, các phương pháp Monte Carlo cũ cho kết quả kém chính xác và không kèm theo gì để biết là đã thành công. Các phương pháp trong truyện này thì khác. Ở đây ta chọn được xác suất thất bại, chẳng hạn nhỏ hơn $10^{-15}$, mà chỉ tốn thêm chút ít.

*Nguồn: N. Halko, P.-G. Martinsson và J. A. Tropp, Finding structure with randomness, SIAM Review 53 (2011), arXiv 0909.4061.*

**Một người đi trước.** Cũng các tác giả ấy cho rằng phương pháp đầu tiên dùng ngẫu nhiên cho các bảng lớn có lẽ là của Dixon, để ước lượng chuẩn và số điều kiện. Trước ông, John von Neumann và Herman Goldstine đã dùng đến sự ngẫu nhiên, nhưng cho việc khác: làm mô hình cho sai số làm tròn của máy.

*Nguồn: N. Halko, P.-G. Martinsson và J. A. Tropp, Finding structure with randomness, SIAM Review 53 (2011), arXiv 0909.4061.*
