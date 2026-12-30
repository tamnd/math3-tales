---
title: Hai quyển sổ, một tích
form: 2
quote: "Tôi có hai trăm trang giấy và đúng một ý kiến."
by: "Quyển sổ toàn số 1, trên giá thứ hai"
---

Chìa khóa của phòng sổ dài bằng một con cá chép, và bà trưởng phòng bưng nó đi trước, đặt trên một chiếc gối nhỏ. Bà không nỡ từ chối. Alice đã hỏi những quyển sổ từ đâu mà có, trong khi suốt mười một năm nay, khách đến phòng hồ sơ ước số chỉ hỏi mỗi một câu là lối ra ở đâu.

Cánh cửa phía sau chiếc cân mở ra. Những giá sách cao đến tận trần, và trong phòng thoang thoảng mùi hồ dán. Mỗi quyển sổ giữ đáp số của một quầy, và đáp số của số $n$ nằm ở trang $n$. Quyển sổ dày của quầy thứ hai vẫn ở đúng chỗ hai bạn đã thấy người ta cắm vào, giữa hai quyển mỏng. Trang 12 của quyển ấy ghi số 28, vì các ước của 12 cộng lại được 28.

![Hình 1. Phòng sổ. Trên mỗi gáy sổ có ký hiệu của một quầy. Quyển dày ghi tổng các ước đứng giữa hai quyển mỏng.](figs/01-vi.svg)

Hai quyển mỏng là của các ô cửa nhỏ cuối hành lang. Bên trái là quyển $\mathrm{id}$, trả lại cho mỗi số chính số ấy, nên trang 12 ghi 12. Bên phải là quyển $1$. Trang nào của quyển này cũng ghi số 1, đọc từ đầu đến cuối mà tim không đập nhanh thêm nhịp nào. Còn trên bìa sau của quyển dày, ai đó đã viết bằng bút chì: *trái với phải*.

"Ai viết những quyển này ạ?" Alice thì thầm.

"Chẳng ai viết," bà trưởng phòng thì thầm đáp. "Ngày đầu ở đây chỉ có một người thư ký với vài quyển sổ mỏng. Các quyển khác là đem trộn mà thành."

## Trộn hai quyển sổ như thế nào?

Oliver mở cả hai quyển mỏng ở trang 12 rồi nhân, vì cây kéo hôm trước đã dạy cậu nhân. Mười hai nhân một là 12. Quyển dày thì ghi 28. Cậu thử cộng, được 13. Cậu nhìn quyển dày với vẻ trách móc.

Cậu quên mất mình đang ở phòng hồ sơ nào. Ở đây người ta không chỉ hỏi chính con số, mà hỏi cả những gì chia hết con số ấy. Bà trưởng phòng cắt một băng giấy, viết các ước của 12 lên đó từ bé đến lớn, rồi gập đôi lại.

![Hình 2. Băng giấy của 12 đã gập đôi. Hai số nằm chồng lên nhau có tích bằng 12. Với băng giấy của 9, nếp gập đi qua số 3.](figs/02-vi.svg)

Bây giờ 1 nằm trên 12, 2 nằm trên 6, còn 3 nằm trên 4. Cặp nào cũng có tích bằng 12. Đó không phải là trò khéo của băng giấy. Nếu $d$ là ước của 12 thì $12/d$ cũng là ước của 12, và số này càng lớn thì số kia càng bé. Vì thế dãy đọc từ trái sang và dãy đọc từ phải sang khớp nhau. Riêng với số chính phương thì có một ước đứng giữa, tự bắt cặp với chính mình, như số 3 của 9.

Các cặp ấy cho biết phải mở trang nào. Mở quyển thứ nhất ở trang $d$, với $d$ là một ước, và mở quyển thứ hai ở trang của số cùng cặp, tức trang $12/d$. Nhân hai số tìm thấy ở đó. Làm như vậy với mọi ước, rồi cộng các kết quả lại. Tổng ấy được ghi vào trang 12 của quyển sổ mới. Vì hai quyển khác nhau nên mỗi cặp phải đọc cả xuôi lẫn ngược: một lần 2 bên trái, 6 bên phải, một lần 6 bên trái, 2 bên phải.

![Hình 3. Trang 12 của quyển sổ mới. Mỗi cột là một ước d. Các tích ở hàng dưới cùng được cộng lại.](figs/03-vi.svg)

Tổng là 28, và bây giờ thì rõ mỗi quyển mỏng góp vào việc gì. Quyển bên trái mang chính các ước đến. Quyển bên phải lần nào cũng nói 1, tức là "cho cả số này vào nữa". Vậy cái thu được là tổng các ước, ở trang này và ở mọi trang khác.

Cách trộn này gọi là **tích chập Dirichlet**, theo tên nhà toán học Dirichlet. Chữ "chập" ở đây cũng là chữ "chập" khi ta chập hai sợi chỉ, hay chập hai nửa băng giấy vào nhau. Người ta viết phép trộn bằng một ngôi sao:

$$(f*g)(n)=\sum_{d\mid n}f(d)\cdot g\!\left(\frac nd\right)$$

Dấu lớn là chữ S của Hy Lạp, đọc là "tổng". Phía dưới ghi tổng ấy chạy qua những gì, ở đây là mọi $d$ chia hết $n$. Ngôi sao không phải là dấu nhân. $f\cdot g$ là cách Oliver thử lúc đầu, trang 12 nhân với trang 12.

## Những quyển sổ làm từ quyển sổ khác

Trong phòng có một chiếc bàn, một ngọn đèn và một lọ hồ dán. Oliver bèn trộn tất cả những gì với tay lấy được. Cậu thích nhất là để quyển toàn số 1 ở bên phải, vì khi ấy cậu chỉ còn phải cộng.

| Quyển thứ nhất | Đáp số cho 1, 2, 3, 4, 6, 12 | Trộn với $1$, trang 12 | Giống quyển |
|---|---|---:|---|
| $1$ | 1, 1, 1, 1, 1, 1 | 6 | $\tau$, số các ước |
| $\mathrm{id}$ | 1, 2, 3, 4, 6, 12 | 28 | $\sigma$, tổng các ước |
| $\varphi$ | 1, 1, 2, 2, 2, 4 | 12 | $\mathrm{id}$, chính số ấy |

Hàng đầu chỉ là đếm: mỗi ước góp một số 1. Hàng cuối là chuyện hình chữ nhật lát gạch hôm trước, khi đếm số lạ của mọi ước rồi cộng lại thì được chính con số ban đầu. Vậy là nửa giá sách đã được làm ra từ vài quyển mỏng. Hai người thư ký ở quầy thứ nhất và quầy thứ hai đề nghị báo tin này cho họ thật nhẹ nhàng.

Nếp gập ấy còn dùng được vào việc gì khác? Hãy viết 1, 2, 3, 4, 5, 6 lên băng giấy rồi gập đôi. Lần này hai số nằm chồng lên nhau cộng lại được 7, và đọc cả xuôi lẫn ngược thì đó là sáu cách gieo hai con xúc xắc để được 7 chấm.

![Hình 4. Vẫn nếp gập ấy, với phép cộng ở chỗ phép nhân.](figs/04-vi.svg)

Khi phép cộng đứng vào chỗ phép nhân, công thức này gọi gọn là tích chập. Máy tính dùng nó khi thêm tiếng vang vào giọng hát, hay khi làm nhòe một bức ảnh. Lúc ấy hai thứ bắt cặp với nhau là hai thời điểm, hoặc hai điểm ảnh, còn việc nhân rồi cộng thì vẫn y như trên bàn của Oliver.

## Quay ngược lại, và đặt dấu ngoặc

Có phải để ý xem quyển nào bên trái, quyển nào bên phải không? Hãy quay ngược băng giấy. Bây giờ 12 nằm trên 1, chứ không phải 1 nằm trên 12. Các cặp thì vẫn thế, mà cặp nào cũng được đọc cả xuôi lẫn ngược, nên chẳng thêm gì và cũng chẳng mất gì. Vậy $f*g=g*f$.

Với ba quyển thì có thêm một câu hỏi. Ta có thể trộn hai quyển đầu trước rồi mới đến quyển thứ ba, hoặc trộn hai quyển cuối trước. Alice thử với trang 6. Ở đó, mỗi cách viết $6=a\cdot b\cdot c$ cho một tích của ba số, với $a$ là trang của quyển thứ nhất, $b$ của quyển thứ hai, $c$ của quyển thứ ba.

![Hình 5. Chín cách viết 6 thành tích của ba số. Bên trái, các thẻ có cùng a · b nằm chung một chồng. Bên phải, các thẻ có cùng b · c nằm chung một chồng.](figs/05-vi.svg)

Trộn hai quyển đầu trước thì các thẻ có cùng $a\cdot b$ được gom thành chồng. Trộn hai quyển cuối trước thì các thẻ có cùng $b\cdot c$ được gom thành chồng. Nhưng cả hai lần đều là chín tấm thẻ ấy, và cuối cùng mọi chồng đều đổ chung vào một chỗ. Vậy dấu ngoặc đặt ở đâu cũng được: $(f*g)*h=f*(g*h)$.

Trông thì như một quy tắc dành cho người mê dấu ngoặc. Nhưng rồi Alice trộn quyển $\varphi$ với quyển $\tau$. Ở trang 12 cô phải cộng $6+4+6+4+4+4$, và được 28. Con số này sáng nay cô đã gặp rồi. Phải chăng $\varphi*\tau$ chính là quyển dày? Cô có thể trộn hết trang này đến trang khác suốt cả đời mà vẫn không chắc về trang kế tiếp. Thay vào đó, cô nhìn lại hai quyển sổ. Quyển $\tau$ cũng do trộn mà thành: đó là $1*1$. Vậy thì

$$\varphi*\tau=\varphi*(1*1)=(\varphi*1)*1=\mathrm{id}*1=\sigma.$$

Chỉ một dòng, mà đúng cho mọi trang, kể cả những trang chưa ai mở ra bao giờ. Trộn sổ là để làm được việc ấy. Từ đây ta không tính với từng con số nữa. Ta tính với cả quyển sổ.

## Một giờ với quyển mỏng thứ ba

Oliver còn tìm thấy một quyển mỏng nữa, của ô cửa nhỏ thứ ba. Quyển ấy tên là $\varepsilon$, chữ e của Hy Lạp. Trang 1 ghi số 1, mọi trang sau đều ghi số $0$. Cậu tưởng ai đó viết dở rồi bỏ. Thương tình, cậu đem trộn với quyển dày.

::: {.verse}
**Một giờ với quyển sổ mỏng**

| Lấy quyển dày trên giá
| Đem trộn với quyển gầy,
| Nhân rồi cộng, mải miết
| Đến bốn rưỡi chiều nay.
|
| Trang sáu ghi mười hai
| Thì vẫn mười hai đó.
| Trang bảy vẫn là tám,
| Chẳng sai một chấm nhỏ.
|
| Cậu than: "Công cốc rồi!
| Y nguyên như quyển cũ."
| Bà khen: "Thế là đúng,
| Trang nào trang ấy đủ."
:::

![Hình 6. Trang 6 khi trộn với ε. Các số 0 xóa hết, chỉ chừa cột cuối, nơi số cùng cặp là 1.](figs/06-vi.svg)

Sao chẳng có gì thay đổi? Vì quyển $\varepsilon$ chỉ lên tiếng ở trang 1. Mà số cùng cặp với $d$ chỉ bằng 1 khi $d$ là chính số đang xét, nên chỉ còn lại đúng trang ấy. Với phép trộn, $\varepsilon$ giữ vai của số 1 trong phép nhân: $f*\varepsilon=f$. Vì thế bà trưởng phòng vẫn cho lau ô cửa thứ ba, dù chẳng bao giờ có ai đứng đó. Muốn biết một việc có gỡ lại được hay không, trước hết phải có ký hiệu cho câu "chưa có gì xảy ra".

## Đường về

Và đó đúng là điều Alice đang muốn biết. Giọt mực đã rơi vào cốc nước thì không lấy ra được nữa. Nếu ai đó đã trộn quyển $f$ với quyển toàn số 1, để giờ đây chỉ còn lại các tổng, thì quyển $f$ có mất hẳn không?

Giả sử có một quyển $g$ khử được các số 1, nghĩa là $1*g=\varepsilon$. Khi ấy dấu ngoặc sẽ lo nốt phần còn lại:

$$(f*1)*g=f*(1*g)=f*\varepsilon=f$$

Vậy chỉ cần một quyển sổ gỡ duy nhất, và quyển ấy dùng được cho mọi $f$. Có quyển nào như thế không? Alice lấy một quyển trắng và một cây bút chì. Khi trộn $g$ với $1$, trang $n$ là tổng của mọi $g(d)$, với $d$ là ước của $n$. Tổng ấy phải bằng 1 ở trang 1, và bằng $0$ ở mọi trang sau.

Trang 1 chỉ có ước 1, nên $g(1)=1$. Ở trang 2 cần có $g(1)+g(2)=0$, nên $g(2)=-1$. Trang 3 cũng thế. Ở trang 4 cần có $g(1)+g(2)+g(4)=0$. Hai số đầu đã khử nhau, nên $g(4)=0$.

![Hình 7. Điền quyển sổ gỡ. Hàng n ghi các giá trị tại những ước của n, và tổng của chúng phải bằng số ở bên phải. Trong mỗi hàng chỉ có ô màu cam là mới.](figs/07-vi.svg)

Mỗi hàng chỉ có một ô mới, là ô cuối. Mọi ước khác đều nhỏ hơn nên đã được điền từ trước. Ô mới phải bằng đúng phần còn thiếu. Cứ như vậy mà điền hết cả quyển, không phải lựa chọn gì và cũng không bao giờ bị tắc. Vậy là quyển sổ gỡ có thật, và chỉ có một quyển.

Nếu ở chỗ quyển toàn số 1 là một quyển khác thì sao? Khi ấy, ở mỗi trang, số chưa biết $g(n)$ bị nhân với $f(1)$, và ta phải chia cho $f(1)$. Nếu $f(1)$ là 3 hay $-5$ thì vẫn ổn. Nếu là $0$ thì hỏng. Lúc đó trang 1 của quyển trộn ra luôn là $0$, làm cách nào cũng không thành số 1 cần có. Chuông nhỏ của quầy thứ tư reo $0$ tiếng cho số 1, vì vậy $\omega$ không có quyển sổ gỡ. Tất cả tùy vào trang đầu tiên.

## Có phải kiểm tra từng trang không?

Buổi chiều, Oliver trộn các con dấu $\lambda$ với quyển toàn số 1. Đó là quy tắc buổi chiều của quầy thứ năm: số khối trong va li chẵn thì cộng, lẻ thì trừ. Từ trang 1 đến trang 10, cậu được 1, 0, 0, 1, 0, 0, 0, 0, 1, 0. Số 1 nằm ở các trang 1, 4 và 9. Phải chăng quyển mới nói 1 với các số chính phương và nói $0$ với mọi số khác? Cậu thở dài, định bắt đầu với trang 11.

Không cần thế. Ta nhớ rằng một hàm là nhân tính nếu được phép cắt giữa hai số lạ nhau, và khi ấy chỉ cần biết các lũy thừa của số nguyên tố. Hai quyển nhân tính trộn với nhau lại được một quyển nhân tính. Mỗi cặp của 12 là một cặp của 4 trút chung với một cặp của 3, nên các tích ở trang 12 xếp thành một hình chữ nhật, một cạnh của 4, một cạnh của 3. Quyển "Có phải số chính phương không?" cũng nhân tính, vì một số là số chính phương khi mỗi loại khối xuất hiện một số chẵn lần, và về chuyện này thì hai số lạ nhau chẳng ảnh hưởng gì đến nhau. Vậy chỉ cần so hai quyển ở các lũy thừa của số nguyên tố.

| Trang | Con dấu tại các ước | Tổng | Có phải số chính phương? |
|---|---|---:|---|
| $p$ | $1,-1$ | 0 | không |
| $p^2$ | $1,-1,1$ | 1 | phải |
| $p^3$ | $1,-1,1,-1$ | 0 | không |
| $p^4$ | $1,-1,1,-1,1$ | 1 | phải |

Với số nguyên tố $p$ nào thì bảng cũng cứ thế mà tiếp tục, nên hai quyển bằng nhau ở mọi trang. Nhưng cả hai quyển đều phải nhân tính. Chuông nhỏ $\omega$ reo một tiếng ở mỗi lũy thừa của số nguyên tố, giống hệt quyển $1$ ở đó cũng ghi 1. Vậy mà đến trang 6 thì chuông reo hai tiếng.

## Con đường đã đi

![Hình 8. Từ một băng giấy đến quyển sổ gỡ được phép trộn.](figs/08-vi.svg)

Bà trưởng phòng ghim cách làm vào mặt trong cánh cửa, để khỏi phải thì thầm lại từ đầu mỗi lần có người hỏi:

::: {.verse}
**Cách trộn hai quyển sổ**

| Ước nào viết xuống thành hàng,
|     Gập đôi băng giấy, khẽ khàng mà soi.
| Một, mười hai đã thành đôi,
|     Hai tìm gặp sáu, ba ngồi bốn trông.
| Nhân vào rồi cộng cho xong,
|     Đọc xuôi đọc ngược đủ vòng mới thôi.
| Muốn tìm quyển gỡ, bạn ơi,
|     Trang đầu hãy ngó một nơi trước nào.
| Tròn xoe một số không, chào!
|     Gỡ sao cho được, biết bao giờ thành.
:::

Đèn trong phòng đã tắt. Alice chép sáu trang đầu của quyển sổ gỡ lên một mẩu giấy, kẹp làm dấu vào quyển sổ Oliver vừa trộn. Ra đến cửa, cô còn ngoái nhìn mẩu giấy lần nữa. Ta đã gặp dãy 1, $-1$, $-1$, 0, $-1$, 1 này ở đâu rồi nhỉ?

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
| Trộn hai hàm nhân tính | Cặp của 4 trút chung cặp của 3 | Chỉ kiểm tra lũy thừa nguyên tố |

## Thử nghĩ xem

1. Hãy trộn quyển $\mathrm{id}$ với chính quyển ấy. Trang 12 ghi số mấy? Trang $n$ ghi gì?
2. Trong ba quyển $\varphi$, $\mu$, $\omega$, những quyển nào có quyển sổ gỡ?
3. Hãy trộn quyển $\tau$ với quyển sổ gỡ $g$ ở trên. Ta được quyển nào? Tìm câu trả lời mà không mở trang nào, rồi kiểm tra lại ở trang 4.

::: {.answers}
**Lời giải.** 1. Tích nào cũng là $d\cdot(12/d)=12$, và có sáu tích, nên trang 12 ghi 72. Trang $n$ ghi $n\cdot\tau(n)$. 2. $\varphi(1)=1$ và $\mu(1)=1$, nên hai quyển này có. $\omega(1)=0$, nên $\omega$ thì không. 3. $\tau*g=(1*1)*g=1*(1*g)=1*\varepsilon=1$, tức là quyển toàn số 1. Ở trang 4: $\tau(4)\cdot g(1)+\tau(2)\cdot g(2)+\tau(1)\cdot g(4)=3-2+0=1$.
:::

## Ghi chú lịch sử

**Không có từ tiếng Anh nào cho hay.** Với các đường cong và với xác suất, người ta cũng có phép trộn như thế. Năm 1906, David Hilbert dùng cho nó một từ tiếng Đức là *Faltung*, nghĩa là gấp lại. Tiếng Anh thì lúng túng. Năm 1932, Aurel Wintner viết "folding expression", tức là biểu thức gấp. Năm 1933, Norbert Wiener giữ nguyên từ tiếng Đức trong sách của mình và giải thích rằng tiếng Anh không có từ nào thích hợp. Thật ra vẫn có một từ, hiếm gặp và hơi trang trọng, và một năm sau Wintner đem ra dùng: *convolution*. Từ ấy còn lại đến nay. Vậy băng giấy gập đôi của bà trưởng phòng làm đúng như cái tên đã nói.

*Nguồn: John Aldrich, mục "Convolution", trong Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Những quyển sách chôn trong vườn.** Ngày 18 tháng 4 năm 1906, San Francisco có động đất lớn, rồi lửa bùng lên. Eric Temple Bell khi ấy là một thầy giáo trẻ, về sau có nghiên cứu về các hàm số học. Thấy lửa sắp thiêu cả ngôi nhà trọ của mình, ông đem sách ra vườn chôn, trong đó có quyển ông quý nhất, một cuốn lý thuyết số của Édouard Lucas. Ông đào chưa đủ sâu. Hơi nóng làm sách cháy sém, nhưng vẫn đọc được, và ông giữ chúng đến cuối đời. Không phải thứ gì cũng có nghịch đảo, và một trang sách cháy sém là một ví dụ.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Eric Temple Bell".*
