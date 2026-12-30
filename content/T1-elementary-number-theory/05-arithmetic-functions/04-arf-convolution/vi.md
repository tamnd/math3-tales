---
title: Hai quyển sổ, một tích
form: 2
quote: "Số nào tôi cũng dành cho một trang, còn ý kiến thì tôi chỉ có một."
by: "Quyển sổ toàn số 1, trên giá cao nhất"
---

Chìa khóa của phòng sổ dài bằng một con cá chép, và bà trưởng phòng bưng nó đi trước, đặt trên một chiếc gối nhỏ. Alice đã hỏi những quyển sổ từ đâu mà có, trong khi suốt mười một năm nay, khách đến phòng hồ sơ ước số chỉ hỏi mỗi một câu là lối ra ở đâu.

Cánh cửa phía sau chiếc cân mở ra. Những giá sách cao đến tận trần, và trong phòng thoang thoảng mùi hồ dán. Mỗi quyển sổ giữ đáp số của một quầy, và đáp số của số $n$ nằm ở trang $n$. Quyển sổ dày của quầy thứ hai vẫn ở đúng chỗ hai bạn đã thấy người ta cắm vào, giữa hai quyển mỏng. Trang 12 của quyển ấy ghi số 28, vì các ước của 12 cộng lại được 28.

![Hình 1. Phòng sổ. Trên mỗi gáy sổ có ký hiệu của một quầy. Quyển dày ghi tổng các ước đứng giữa hai quyển mỏng.](figs/01-vi.svg)

Bên trái là quyển $\mathrm{id}$, trả lại cho mỗi số chính số ấy, nên trang 12 ghi 12. Bên phải là quyển $1$. Trang nào của quyển này cũng ghi số 1, đọc từ đầu đến cuối mà chẳng thấy hồi hộp chút nào. Không quầy nào phải giữ những quyển như thế, vì ai cũng điền được mà không cần mở va li. Trên bìa sau của quyển dày có người đã viết bằng bút chì: *trái với phải*.

"Thế nghĩa là gì ạ?" Alice thì thầm.

"Là quyển này do hai quyển kia trộn thành," bà trưởng phòng thì thầm đáp. "Ở đây nhiều quyển trộn từ sổ mỏng mà ra lắm."

## Trộn hai quyển sổ như thế nào?

Oliver mở cả hai quyển mỏng ở trang 12 rồi nhân, vì cây kéo hôm trước đã dạy cậu nhân. Mười hai nhân một là 12. Quyển dày thì ghi 28. Cậu thử cộng, được 13.

Ở đây người ta không chỉ hỏi chính con số, mà hỏi cả các ước của số ấy. Bà trưởng phòng cắt một băng giấy, viết các ước của 12 lên đó từ bé đến lớn, rồi gập đôi lại.

![Hình 2. Băng giấy của 12 đã gập đôi. Hai số nằm chồng lên nhau có tích bằng 12. Với băng giấy của 9, nếp gập đi qua số 3.](figs/02-vi.svg)

Bây giờ 1 nằm trên 12, 2 nằm trên 6, còn 3 nằm trên 4. Cặp nào cũng có tích bằng 12. Nếu $d$ là ước của 12 thì $12/d$ cũng là ước của 12, và số này càng lớn thì số kia càng bé. Riêng với số chính phương thì có một ước đứng giữa, tự bắt cặp với chính mình, như số 3 của 9.

Các cặp ấy cho biết phải mở trang nào. Mở quyển thứ nhất ở trang $d$, với $d$ là một ước, mở quyển thứ hai ở trang $12/d$, rồi nhân hai số tìm thấy. Làm như vậy với mọi ước. Có sáu ước nên có sáu tích: cặp 2 và 6 được đọc hai lần, một lần 2 bên trái, một lần 6 bên trái. Cộng sáu tích lại, ta được số phải ghi vào trang 12 của quyển sổ mới.

![Hình 3. Trang 12 của quyển sổ mới. Mỗi cột là một ước d. Các tích ở hàng dưới cùng được cộng lại.](figs/03-vi.svg)

Tổng là 28. Quyển bên trái đưa ra chính các ước. Quyển bên phải lần nào cũng nói 1, tức là "cho cả số này vào nữa". Thế là ta được tổng các ước, ở trang này và ở mọi trang khác.

Cách trộn này gọi là **tích chập Dirichlet**, theo tên một nhà toán học. "Chập" là áp hai thứ vào nhau, như hai nửa băng giấy. Người ta viết phép trộn bằng một ngôi sao:

$$(f*g)(n)=\sum_{d\mid n}f(d)\cdot g\!\left(\frac nd\right)$$

Dấu lớn là chữ S của Hy Lạp, đọc là "tổng". Phía dưới ghi tổng ấy chạy qua những gì, ở đây là mọi ước $d$ của $n$. Ngôi sao không phải là dấu nhân. $f\cdot g$ là cách Oliver thử lúc đầu, trang 12 nhân với trang 12.

## Những quyển sổ làm từ quyển sổ khác

Trong phòng có một chiếc bàn, một ngọn đèn và một lọ hồ dán. Oliver bèn trộn tất cả những gì với tay lấy được. Cậu thích nhất là để quyển toàn số 1 ở bên phải, vì khi ấy cậu chỉ còn phải cộng.

| Quyển thứ nhất | Đáp số cho 1, 2, 3, 4, 6, 12 | Trộn với $1$, trang 12 | Giống quyển |
|---|---|---:|---|
| $1$ | 1, 1, 1, 1, 1, 1 | 6 | $\tau$, số các ước |
| $\mathrm{id}$ | 1, 2, 3, 4, 6, 12 | 28 | $\sigma$, tổng các ước |
| $\varphi$ | 1, 1, 2, 2, 2, 4 | 12 | $\mathrm{id}$, chính số ấy |

Hàng đầu chỉ là đếm: mỗi ước góp một số 1. Hàng cuối là chuyện hình chữ nhật lát gạch hôm trước, khi đếm số lạ của mọi ước rồi cộng lại thì được chính con số ban đầu.

## Quay ngược lại, và đặt dấu ngoặc

Có phải để ý xem quyển nào bên trái, quyển nào bên phải không? Hãy quay ngược băng giấy. Bây giờ 12 nằm trên 1. Các cặp thì vẫn thế, mà cặp nào cũng được đọc cả xuôi lẫn ngược, nên vẫn là sáu tích ấy. Vậy $f*g=g*f$.

Với ba quyển thì có thêm một câu hỏi. Ta có thể trộn hai quyển đầu trước rồi mới đến quyển thứ ba, hoặc trộn hai quyển cuối trước. Alice thử với trang 6. Ở đó, mỗi cách viết $6=a\cdot b\cdot c$ cho một tích của ba số, với $a$ là trang của quyển thứ nhất, $b$ của quyển thứ hai, $c$ của quyển thứ ba.

![Hình 4. Chín cách viết 6 thành tích của ba số. Bên trái, các thẻ có cùng a · b nằm chung một chồng. Bên phải, các thẻ có cùng b · c nằm chung một chồng.](figs/04-vi.svg)

Trộn hai quyển đầu trước thì các thẻ có cùng $a\cdot b$ được gom thành chồng. Trộn hai quyển cuối trước thì các thẻ có cùng $b\cdot c$ được gom thành chồng. Nhưng cả hai lần đều là chín tấm thẻ ấy, và cuối cùng mọi chồng đều đổ chung vào một chỗ. Vậy dấu ngoặc đặt ở đâu cũng được: $(f*g)*h=f*(g*h)$.

Quy tắc này dùng để làm gì? Alice trộn quyển $\varphi$ với quyển $\tau$. Ở trang 12, cô bé phải cộng $6+4+6+4+4+4$, và được 28. Đó là con số trong quyển dày. Phải chăng $\varphi*\tau$ chính là $\sigma$? Trộn thêm bao nhiêu trang đi nữa, Alice vẫn không chắc được về trang kế tiếp. Thế là cô bé nhìn lại hai quyển sổ. Quyển $\tau$ cũng do trộn mà thành: đó là $1*1$. Vậy thì

$$\varphi*\tau=\varphi*(1*1)=(\varphi*1)*1=\mathrm{id}*1=\sigma.$$

Chỉ một dòng, mà đúng cho mọi trang, kể cả những trang chưa ai mở ra bao giờ. Ở đây ta xếp đặt cả quyển sổ dễ như xếp đặt các thừa số trong một tích.

## Một giờ với quyển sổ mỏng

Oliver còn tìm thấy một quyển mỏng nữa. Quyển ấy tên là $\varepsilon$, chữ e của Hy Lạp. Trang 1 ghi số 1, mọi trang sau đều ghi số $0$. Cậu tưởng ai đó viết dở rồi bỏ. Thương tình, cậu đem trộn với quyển dày.

::: {.verse}
**Một giờ với quyển sổ mỏng**

| Lấy quyển dày trên giá
| Đem trộn quyển mỏng này,
| Nhân rồi cộng, mải miết
| Suốt một giờ luôn tay.
|
| Trang sáu ghi mười hai
| Thì vẫn mười hai đó.
| Trang bảy vẫn là tám,
| Chẳng sai một chấm nhỏ.
|
| Cậu than: "Công cốc rồi!
| Y nguyên như quyển cũ."
| Bà khen: "Vậy là đúng,
| Không thừa mà vẫn đủ."
:::

![Hình 5. Trang 6 khi trộn với ε. Các số 0 xóa hết, chỉ chừa cột cuối, nơi số cùng cặp là 1.](figs/05-vi.svg)

Sao chẳng có gì thay đổi? Vì quyển $\varepsilon$ chỉ lên tiếng ở trang 1. Mà số cùng cặp với $d$ chỉ bằng 1 khi $d$ là chính số đang xét, nên chỉ còn lại đúng trang ấy. Với phép trộn, $\varepsilon$ giữ vai của số 1 trong phép nhân: $f*\varepsilon=f$. Đó là ký hiệu cho câu "chưa có gì xảy ra".

## Gỡ ra như cũ

Giọt mực đã rơi vào cốc nước thì không lấy ra được nữa. Nếu ai đó đã trộn quyển $f$ với quyển toàn số 1, để giờ đây chỉ còn lại các tổng, thì quyển $f$ có mất hẳn không?

Giả sử có một quyển $g$ khử được các số 1, nghĩa là $1*g=\varepsilon$. Khi ấy dấu ngoặc sẽ lo nốt phần còn lại:

$$(f*1)*g=f*(1*g)=f*\varepsilon=f$$

Vậy chỉ cần một quyển sổ gỡ duy nhất, và quyển ấy dùng được cho mọi $f$. Có quyển nào như thế không? Alice lấy một quyển trắng và một cây bút chì. Khi trộn $g$ với $1$, trang $n$ là tổng của mọi $g(d)$, với $d$ là ước của $n$. Tổng ấy phải bằng 1 ở trang 1, và bằng $0$ ở mọi trang sau.

Trang 1 chỉ có ước 1, nên $g(1)=1$. Ở trang 2 cần có $g(1)+g(2)=0$, nên $g(2)=-1$. Trang 3 cũng thế. Ở trang 4 cần có $g(1)+g(2)+g(4)=0$. Hai số đầu đã khử nhau, nên $g(4)=0$.

![Hình 6. Điền quyển sổ gỡ. Hàng n ghi các giá trị tại những ước của n, và tổng của chúng phải bằng số ở bên phải. Trong mỗi hàng chỉ có ô màu cam là mới.](figs/06-vi.svg)

Mỗi hàng chỉ có một ô mới, là ô cuối. Mọi ước khác đều nhỏ hơn nên đã được điền từ trước. Ô mới phải bằng đúng phần còn thiếu. Cứ như vậy mà điền hết cả quyển, trang nào cũng chỉ có một cách. Vậy là quyển sổ gỡ có thật, và chỉ có một quyển.

Nếu thay quyển toàn số 1 bằng một quyển $f$ khác thì sao? Khi ấy, ở mỗi trang, số chưa biết $g(n)$ bị nhân với $f(1)$, và ta phải chia cho $f(1)$. Nếu $f(1)$ là 3 hay $-5$ thì vẫn ổn. Nếu là $0$ thì hỏng. Lúc đó trang 1 của quyển trộn ra luôn là $0$, làm cách nào cũng không thành số 1 cần có. Chuông nhỏ của quầy thứ tư reo $0$ tiếng cho số 1, vì vậy $\omega$ không có quyển sổ gỡ.

## Chỉ cần lũy thừa của số nguyên tố

Quầy thứ hai và quầy thứ ba đều nhân tính: cắt va li thành hai số lạ nhau thì được phép nhân hai đáp số. Hai quyển sổ có tính chất ấy mà trộn với nhau thì quyển mới cũng có. Hãy xem lại trang 12 của quyển dày, và cắt 12 thành 4 với 3. Mỗi ước của 12 là một ước của 4 nhân với một ước của 3, nên sáu tích xếp được thành một hình chữ nhật:

| | ước của 4: 1 | ước của 4: 2 | ước của 4: 4 | Tổng |
|---|---:|---:|---:|---:|
| ước của 3: 1 | 1 | 2 | 4 | 7 |
| ước của 3: 3 | 3 | 6 | 12 | 21 |

Cộng cả sáu số thì được $(1+2+4)\cdot(1+3)=7\cdot4$, tức là trang 4 nhân với trang 3. Vì thế, muốn so hai quyển nhân tính với nhau, ta chỉ cần xem các trang là lũy thừa của số nguyên tố.

Thiếu tính chất ấy là hỏng. Thử với quyển $\omega$ của chiếc chuông nhỏ. Ở các trang 2, 3, 4, 5, 7, 8, 9, và ở mọi lũy thừa của số nguyên tố, quyển này ghi số 1, giống hệt quyển toàn số 1. Nhưng ở trang 6 thì chuông reo hai tiếng. Hai quyển giống nhau ở mọi lũy thừa của số nguyên tố mà vẫn là hai quyển khác nhau.

## Con đường đã đi

![Hình 7. Từ một băng giấy đến quyển sổ gỡ được phép trộn.](figs/07-vi.svg)

Bà trưởng phòng ghim cách làm vào mặt trong cánh cửa:

::: {.verse}
**Cách trộn hai quyển sổ**

| Bao nhiêu ước, viết thành hàng,
|     Gập đôi băng giấy, nhẹ nhàng mà soi.
| Một, mười hai đứng thành đôi,
|     Hai đi với sáu, bốn thời với ba.
| Cặp nào cũng phải nhân qua,
|     Đọc xuôi, đọc ngược, cộng ra rồi ghi.
| Muốn tìm quyển gỡ, khó gì,
|     Trang đầu xem trước, rồi thì hẵng hay.
| Số không nằm sẵn ở đây
|     Thì xin gác bút, về ngay uống trà.
:::

Đèn trong phòng đã tắt. Alice chép sáu trang đầu của quyển sổ gỡ lên một mẩu giấy, kẹp làm dấu vào quyển sổ Oliver vừa trộn. Ra đến cửa, cô bé còn ngoái nhìn mẩu giấy lần nữa. Ta đã gặp dãy 1, $-1$, $-1$, 0, $-1$, 1 này ở đâu rồi nhỉ?

## Bí mật toán học

> **Định nghĩa.** **Tích chập Dirichlet** của hai hàm số học $f$ và $g$ là
>
> $$(f*g)(n)=\sum_{d\mid n}f(d)\,g(n/d)=\sum_{de=n}f(d)\,g(e).$$
>
> **Quy tắc.** $f*g=g*f$, $(f*g)*h=f*(g*h)$, $f*\varepsilon=f$ và $f*(g+h)=f*g+f*h$.
>
> **Định lý.** Có hàm $f^{-1}$ sao cho $f*f^{-1}=\varepsilon$ khi và chỉ khi $f(1)\neq0$. Khi đó chỉ có một hàm như thế: $f^{-1}(1)=1/f(1)$, và với $n>1$
>
> $$f^{-1}(n)=-\frac1{f(1)}\sum_{d\mid n,\ d>1}f(d)\,f^{-1}(n/d).$$
>
> **Định lý.** Nếu $f$ và $g$ là hàm nhân tính thì $f*g$ và $f^{-1}$ cũng là hàm nhân tính.
>
> **Ví dụ.** $\tau=1*1$, $\ \sigma=\mathrm{id}*1$, $\ \mathrm{id}=\varphi*1$.

Cách đọc: $d\mid n$ nghĩa là "$d$ là ước của $n$", và tổng thứ hai chạy qua mọi cặp số nguyên dương $d$, $e$ có tích bằng $n$. $f^{-1}$ là quyển sổ gỡ, sách vở gọi là nghịch đảo Dirichlet của $f$, và khác với $1/f$. Công thức cuối chính là việc Alice làm với quyển sổ trắng: chuyển mọi thứ đã biết sang vế bên kia, rồi chia cho $f(1)$. Quy tắc có $g+h$ nói rằng cộng hai quyển từng trang trước khi trộn hay sau khi trộn cũng như nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích chập $f*g$ | Băng giấy ghi các ước, gập đôi | Tạo hàm mới từ hai hàm cũ |
| $\tau$, $\sigma$, $\mathrm{id}$ do trộn mà thành | Quyển dày giữa hai quyển mỏng | Thấy chúng làm từ gì |
| Đổi chỗ, đặt ngoặc tùy ý | Chín tấm thẻ xếp chồng hai kiểu | Chứng minh một dòng cho mọi trang |
| $\varepsilon$ không làm đổi gì | Một giờ làm ra một bản chép | Biết "gỡ xong" nghĩa là gì |
| Nghịch đảo, nếu $f(1)\neq0$ | Mỗi hàng một ô mới | Lấy lại cái đã bị cộng dồn |
| Trộn hai hàm nhân tính | Ước của 4 và của 3 xếp thành hình chữ nhật | Chỉ cần xem lũy thừa của số nguyên tố |

## Thử nghĩ xem

1. Hãy trộn quyển $\mathrm{id}$ với chính quyển ấy. Trang 12 ghi số mấy? Trang $n$ ghi gì?
2. Trong ba quyển $\varphi$, $\mu$, $\omega$, những quyển nào có quyển sổ gỡ?
3. Hãy trộn quyển $\tau$ với quyển sổ gỡ $g$ ở trên. Ta được quyển nào? Tìm câu trả lời mà không mở trang nào, rồi kiểm tra lại ở trang 4.
4. Quyển $\lambda$ ghi 1 nếu trong va li có một số chẵn khối, tính cả các khối giống nhau, và ghi $-1$ nếu có một số lẻ khối. Hãy trộn quyển ấy với quyển toàn số 1 và tìm các trang từ 1 đến 10. Quyển mới cho biết điều gì? Hãy thử ý của bạn ở các trang $p$, $p^2$, $p^3$ và $p^4$, với $p$ là số nguyên tố.

::: {.answers}
**Lời giải.** 1. Tích nào cũng là $d\cdot(12/d)=12$, và có sáu tích, nên trang 12 ghi 72. Trang $n$ ghi $n\cdot\tau(n)$. 2. $\varphi(1)=1$ và $\mu(1)=1$, nên hai quyển này có. $\omega(1)=0$, nên $\omega$ thì không. 3. $\tau*g=(1*1)*g=1*(1*g)=1*\varepsilon=1$, tức là quyển toàn số 1. Ở trang 4: $\tau(4)\cdot g(1)+\tau(2)\cdot g(2)+\tau(1)\cdot g(4)=3-2+0=1$. 4. Các trang ghi 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, nên có vẻ quyển mới ghi 1 cho số chính phương và 0 cho mọi số khác. Ở trang $p^k$, tổng là $1-1+1-1+\ldots$, bằng 1 nếu $k$ chẵn và bằng 0 nếu $k$ lẻ. Cả hai quyển đều nhân tính, nên như vậy là đã chứng minh xong cho mọi trang.
:::

## Ghi chú lịch sử

**Không có từ tiếng Anh nào cho hay.** Với các đường cong và với xác suất, người ta cũng có phép trộn như thế. Năm 1906, David Hilbert dùng cho nó một từ tiếng Đức là *Faltung*, nghĩa là gấp lại. Tiếng Anh thì lúng túng. Năm 1932, Aurel Wintner viết "folding expression", tức là biểu thức gấp. Năm 1933, Norbert Wiener giữ nguyên từ tiếng Đức trong sách của mình và giải thích rằng tiếng Anh không có từ nào thích hợp. Thật ra vẫn có một từ, hiếm gặp và hơi trang trọng, và một năm sau Wintner đem ra dùng: *convolution*. Từ ấy còn lại đến nay.

*Nguồn: John Aldrich, mục "Convolution", trong Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*
