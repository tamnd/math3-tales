---
title: Đổi chỗ hai bước
form: 2
quote: "Khu đất của chúng tôi mở cửa hằng ngày. Theo chiều ngược lại thì đóng cửa."
by: "Tấm biển trước một bãi đỗ xe"
---

*Bánh trả công xúc tuyết: âm 2,65 lát.* Tờ phiếu bà Sevlumma đưa cho Oliver ghi đúng như thế, có cả con dấu.

Hồi chiều Oliver đã dọn một mảnh mái bằng của kho củi. Hai bên thỏa thuận mỗi mét vuông một lát bánh. Cậu đã ăn trước một lát tạm ứng, và đọc phiếu xong cậu mới hiểu: 2,65 lát ấy không phải cậu được lĩnh, mà là cậu nợ. Tính cả lát đã nằm trong bụng thì cậu nợ 3,65 lát.

"Phiếu tính đúng cả," bà Sevlumma nói, sau khi tính lại lần nữa. "Chỉ thứ tự Oliver ghi là bị ngược."

Một diện tích tính đúng mà vẫn mang sai dấu, sao lại có chuyện ấy?

## Hai bước và một mảnh mái

Oliver đã tả mảnh mái của mình theo kiểu người ta vẫn làm trên bản đồ. Ta đứng ở ống khói và nêu hai bước đi dọc theo hai cạnh. Phần còn lại là một hình bình hành. Cạnh này là bước $\mathbf u=(2;\,0{,}5)$, sang đông 2 mét và lên bắc nửa mét; cạnh kia là $\mathbf v=(0{,}7;\,1{,}5)$.

Alice tính diện tích bằng giấy và kéo. Một hình chữ nhật 2,7 nhân 2 mét ôm vừa mảnh mái, tức là $5{,}4$ mét vuông. Từ đó ta cắt bỏ những gì không thuộc về mảnh mái: hai tam giác ở cạnh $\mathbf u$, cộng lại là $2\cdot0{,}5=1$; hai tam giác ở cạnh $\mathbf v$, cộng lại là $0{,}7\cdot1{,}5=1{,}05$; và hai hình chữ nhật nhỏ, mỗi cái $0{,}7\cdot0{,}5=0{,}35$. Còn lại $5{,}4-1-1{,}05-0{,}7=2{,}65$.

![Hình 1. Mảnh mái nằm trong hình chữ nhật của nó. Phần nhạt bị cắt bỏ, và còn lại 2,65 mét vuông.](figs/01-vi.svg)

Kẻ nuốt hai bước thì không cần kéo. Nó tên là $dx\wedge dy$, đọc là "tích ngoài của dx và dy". Nó nhận hai bước, và từ mỗi bước đọc ra hai con số mà $dx$ và $dy$ của Truyện 16.2 vẫn đọc. Rồi nó nhân chéo và lấy hiệu:

$$(dx\wedge dy)(\mathbf u,\mathbf v)=2\cdot1{,}5-0{,}5\cdot0{,}7=3-0{,}35=2{,}65.$$

Nhưng Oliver lại ghi $\mathbf v$ trước, $\mathbf u$ sau. Khi ấy vẫn phép tính này cho $0{,}7\cdot0{,}5-1{,}5\cdot2=-2{,}65$. Kẻ nuốt bước đã đọc xem bước nào đứng trước. Nếu phải quay ngược chiều kim đồng hồ để đi từ bước thứ nhất tới bước thứ hai thì nó cho dấu cộng; nếu quay theo chiều kim đồng hồ thì dấu trừ. Độ lớn của con số là diện tích, còn dấu cho biết thứ tự.

![Hình 2. Hai lần cùng một mảnh mái. Bên trái, từ bước thứ nhất tới bước thứ hai ta quay ngược chiều kim đồng hồ; bên phải, ta quay theo chiều kim đồng hồ.](figs/02-vi.svg)

::: {.verse}
**Trả công**

| Xúc tuyết tới sẩm tối,
| Phủi tay đi lĩnh công.
| Hai bước chân ghi ngược,
| Thành nợ bánh, khổ không?
|
| Hay trả tuyết lên mái?
| Cậu vác xẻng đi ra.
| Chỉ cần tráo hai bước
| Là bánh về tay ta.
:::

## Vì sao phải có dấu

"Sao nó không báo luôn diện tích, khỏi dấu má gì cho xong?" Oliver hỏi, tay gắp bánh vào đĩa.

Alice thử xem một thứ như vậy phải làm được những gì. Thứ nhất, nó phải công bằng với từng bước trong hai bước, giống như những kẻ nuốt một bước. Một bước dài gấp đôi thì mảnh mái rộng gấp đôi, và khi một bước được ghép từ hai bước thì hai con số cộng lại. Thứ hai, cùng một bước lấy hai lần thì phải cho 0, vì mái ấy không có bề rộng và chẳng bông tuyết nào nằm được trên đó.

| Bước thứ nhất | Bước thứ hai | $dx\wedge dy$ đáp |
|---|---|---:|
| $\mathbf u$ | $\mathbf v$ | $2{,}65$ |
| $\mathbf v$ | $\mathbf u$ | $-2{,}65$ |
| $2\mathbf u$ | $\mathbf v$ | $5{,}3$ |
| $\mathbf u$ | $\mathbf u+\mathbf v$ | $0+2{,}65=2{,}65$ |
| $\mathbf u$ | $\mathbf u$ | $0$ |

Từ hai đòi hỏi ấy, dấu tự nó hiện ra. Hãy lấy bước $\mathbf u+\mathbf v$ hai lần. Câu trả lời phải là 0. Nhưng vì kẻ nuốt bước công bằng, ta tách được thành bốn câu trả lời: $\mathbf u$ với $\mathbf u$, $\mathbf u$ với $\mathbf v$, $\mathbf v$ với $\mathbf u$, $\mathbf v$ với $\mathbf v$. Câu đầu và câu cuối bằng 0. Vậy hai câu ở giữa cộng lại cũng bằng 0, nghĩa là câu này bằng câu kia thêm dấu trừ. Đi ngược lại cũng được: nếu đổi chỗ thì đổi dấu, thì cùng một bước lấy hai lần phải cho một số bằng số đối của chính nó, mà chỉ số 0 mới như vậy.

Ở Chương 12 của tập A2, bác gác kho phải đo những tấm đồng và cũng đi tới đúng hai đòi hỏi này. Cái mới ở đây là tại mỗi điểm của vùng đất, con số đứng phía trước có thể khác đi.

## Ba cái bóng

Trong không gian có nhiều hướng hơn, và một mảnh có thể nằm nghiêng. Bà Sevlumma vẽ một mảnh lưới nhỏ với hai bước $(1;2;0)$ và $(0;1;3)$: đông, bắc, lên trên. Có ba kẻ nuốt bước nhìn nó. Mỗi kẻ chỉ biết hai hướng, và nó đo cái bóng mà mảnh lưới in lên một bức vách hay lên sàn.

| Kẻ nuốt bước | Đọc từ hai bước | Tính | Đáp |
|---|---|---|---:|
| $dy\wedge dz$ | bắc và lên trên: $(2;0)$, $(1;3)$ | $2\cdot3-0\cdot1$ | $6$ |
| $dz\wedge dx$ | lên trên và đông: $(0;1)$, $(3;0)$ | $0\cdot0-1\cdot3$ | $-3$ |
| $dx\wedge dy$ | đông và bắc: $(1;2)$, $(0;1)$ | $1\cdot1-2\cdot0$ | $1$ |

![Hình 3. Mảnh lưới nằm nghiêng và các bóng của nó: 6 trên vách bên trái, 1 trên sàn, và 3 trên vách bên phải, kèm dấu trừ của thứ tự.](figs/03-vi.svg)

Dấu trừ ở giữa lại do thứ tự mà ra. Trong $dz\wedge dx$, độ cao được đọc trước; viết theo thứ tự kia, $dx\wedge dz$, thì nó cho $+3$. Người ta viết như vậy vì đông, bắc, lên trên rồi lại đông là đi thành một vòng. Theo thứ tự ấy, ba con số $(6;-3;1)$ là tích có hướng của hai bước, tức là mũi tên vuông góc với mảnh lưới.

Bây giờ cho nước chảy qua lưới, mỗi giây $P$ mét về đông, $Q$ mét về bắc và $R$ mét lên trên. Ở Chương 15 ta phải tìm xem bao nhiêu nước đi qua một mảnh. Giờ thì đó là một kẻ nuốt hai bước, biết cân ba cái bóng:

$$P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy.$$

Nếu nước chảy theo $(1;1;1)$, tức là mỗi giây một mét theo mỗi hướng trong ba hướng, thì nó đáp $6-3+1=4$. Vậy mỗi giây có 4 mét khối đi qua mảnh này. Giáo sư Abel nãy giờ quét vụn bánh, nhìn dòng chữ và gật đầu. Ông gọi một thứ như thế là **dạng vi phân bậc 2**, hay **2-dạng**, còn cái mái nhỏ nằm giữa các chữ là dấu của **tích ngoài**.

## Có bao nhiêu loại

"Thế ba bước thì sao ạ?" Alice hỏi. Ba bước từ cùng một góc dựng nên một cái hộp xiên, gọi là hình hộp, và $dx\wedge dy\wedge dz$ cho thể tích của nó, kèm theo dấu. Nó nhân từng con số của bước thứ nhất với cái bóng mà hai bước kia in xuống khi bỏ hướng ấy đi, rồi cộng lại. Lấy bước thứ nhất là $(1;1;1)$, quãng nước đi trong một giây, sau đó tới hai bước của mảnh lưới. Ba cái bóng đã có sẵn trong bảng:

$$1\cdot6+1\cdot(-3)+1\cdot1=4.$$

Đó chính là số 4 lúc nãy, và phải như vậy thôi: nước đi qua lưới trong một giây chứa đầy đúng cái hộp xiên này.

Bây giờ ta đếm được số loại. Mỗi **viên gạch** nuốt $k$ bước, chẳng hạn $dx\wedge dy$ khi có hai bước, chọn ra $k$ hướng khác nhau, còn thứ tự chỉ làm đổi dấu. Một **dạng vi phân bậc $k$** là tổng của nhiều viên gạch, trước mỗi viên có một con số, và các con số ấy được phép thay đổi từ nơi này sang nơi khác, như $P$, $Q$, $R$ trong dòng nước.

![Hình 4. Các loại khi có hai, ba và bốn hướng. Mỗi ô là một cách chọn hướng, ô trống là không chọn hướng nào.](figs/04-vi.svg)

Trong không gian có 1, 3, 3 và 1 loại. Vì thế suốt một thời gian dài người ta có thể tưởng độ xoáy là một mũi tên: nó có ba con số, mỗi cặp hướng một số, mà mũi tên cũng có ba con số. Ở một xứ có bốn hướng thì có tới sáu cặp, còn mũi tên chỉ có bốn con số. Nơi ấy không vẽ độ xoáy thành mũi tên được nữa, nhưng viết nó thành một dạng thì chẳng khó gì.

Còn bốn bước trong không gian thì không có loại nào, vì chẳng ai chọn được bốn hướng khác nhau trong ba hướng. Ở đó, kẻ nuốt bốn bước nào công bằng cũng chỉ đáp 0. Mỗi bước trong bốn bước ghép được từ các đoạn sang đông, lên bắc và lên trên. Tách hết ra thì mỗi câu trả lời ứng với bốn đoạn mà chỉ có ba hướng. Thế nào cũng có một hướng xuất hiện hai lần, và câu trả lời ấy là 0.

## Mở ngoặc mà giữ thứ tự

Dấu $\wedge$ còn nhân được cả những dòng dài. Nếu $\alpha$ và $\beta$ là hai kẻ nuốt một bước thì $\alpha\wedge\beta$ nhận hai bước. Nó để $\alpha$ đọc bước thứ nhất, $\beta$ đọc bước thứ hai, rồi trừ đi kết quả khi đổi chỗ hai bước:

$$(\alpha\wedge\beta)(\mathbf u,\mathbf v)=\alpha(\mathbf u)\,\beta(\mathbf v)-\alpha(\mathbf v)\,\beta(\mathbf u).$$

Với $dx$ và $dy$ thì đây là phép nhân chéo trên mái kho củi. Với những dòng dài hơn, ta mở ngoặc như ở trường và chỉ cần nhớ hai điều: $dx\wedge dx=0$, và $dy\wedge dx=-dx\wedge dy$. Chẳng hạn

$$(y\,dx+x\,dy)\wedge(dx-dy)$$

có bốn tích. Hai tích có cùng một hướng hai lần nên bằng 0. Còn lại $-y\,dx\wedge dy$ và $x\,dy\wedge dx=-x\,dx\wedge dy$, cộng lại là $-(x+y)\,dx\wedge dy$. Alice thử ở điểm $(2;1)$, nơi hai dòng là $dx+2\,dy$ và $dx-dy$, với hai bước $(1;0)$ và $(0;1)$. Dòng thứ nhất đáp 1 và 2, dòng thứ hai đáp 1 và $-1$, và $1\cdot(-1)-2\cdot1=-3$. Đó đúng là $-(2+1)$.

![Hình 5. Bốn tích. Hai ô trên đường chéo có cùng một hướng hai lần, nên ở đó là 0. Ở ô dưới bên trái, hai chữ được xếp lại theo thứ tự, nên sinh ra dấu trừ.](figs/05-vi.svg)

Oliver định ghi thành quy tắc: cái gì nhân với chính nó cũng bằng 0. Với 1-dạng thì đúng. Nhưng khi có bốn hướng, Alice tìm được một 2-dạng không nghe lời. Lấy $\alpha=dx_1\wedge dx_2+dx_3\wedge dx_4$, các chỉ số nhỏ là tên của bốn hướng. Mỗi phần nhân với chính nó thì có một hướng xuất hiện hai lần nên bằng 0. Nhưng tích của phần thứ nhất với phần thứ hai vẫn còn, và tích của phần thứ hai với phần thứ nhất cũng vậy. Muốn đưa $dx_3\wedge dx_4$ vượt qua $dx_1\wedge dx_2$ phải đổi chỗ bốn lần, mà bốn lần dấu trừ là dấu cộng. Vậy hai tích ấy bằng nhau, không triệt tiêu nhau, và $\alpha\wedge\alpha=2\,dx_1\wedge dx_2\wedge dx_3\wedge dx_4$.

## Con đường đã đi

![Hình 6. Từ một mảnh mái tới các dạng nuốt bao nhiêu bước cũng được.](figs/06-vi.svg)

Bà Sevlumma gạch dấu trừ đi, và phía dưới tờ phiếu còn đủ chỗ cho mấy dòng:

::: {.verse}
**Hai bước**

| Một nơi, hai bước dựng hình,
| Tráo nhau, dấu cũng tự mình đổi theo.
| Trùng thì mảnh ấy xẹp teo,
| Mỏng như sợi chỉ, nhãn đeo số nào?
|
| Số 0. Còn mảnh trên cao
| Nghiêng nghiêng, ba bóng in vào ba nơi:
| Một trên sàn bếp nằm phơi,
| Hai trên hai vách, cân rồi cộng chung.
:::

Bây giờ hai bạn đã có những thứ chờ một bước và những thứ chờ hai bước. Nhưng trên mảnh nhãn vẫn chỉ có mấy chữ ít ỏi, ở giữa là chữ $d$ nhỏ. Từ thứ chờ một bước, nó làm ra thứ chờ hai bước. Nó lấy bước thứ hai ở đâu ra?

## Bí mật toán học

> **Viên gạch trong mặt phẳng:** $(dx\wedge dy)(\mathbf u,\mathbf v)=u_1v_2-u_2v_1$.
>
> **Khi có $n$ hướng:** với danh sách $I=(i_1,\dots,i_k)$, $i_1<\dots<i_k$, ta đặt $dx_I=dx_{i_1}\wedge\dots\wedge dx_{i_k}$. Từ $k$ bước, nó đọc các hàng $i_1,\dots,i_k$ rồi lấy định thức.
>
> **$k$-dạng:** $\omega=\sum_I a_I\,dx_I$, trong đó các $a_I$ là hàm. Có $\binom nk$ loại. Một **0-dạng** là một hàm.
>
> **Quy tắc:** $\omega$ tuyến tính theo từng bước. Đổi chỗ hai bước thì đổi dấu. Hai bước bằng nhau thì nó cho 0.
>
> **Tích ngoài:** mở ngoặc, với $dx_i\wedge dx_i=0$ và $dx_j\wedge dx_i=-dx_i\wedge dx_j$. Với $k$-dạng $\alpha$ và $l$-dạng $\beta$ thì $\beta\wedge\alpha=(-1)^{kl}\,\alpha\wedge\beta$.
>
> **Trong không gian:** $(P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy)(\mathbf u,\mathbf v)=(P;Q;R)\cdot(\mathbf u\times\mathbf v)$.

Ký hiệu $\sum_I$ nghĩa là cộng qua mọi danh sách $I$ gồm $k$ hướng xếp tăng dần từ trái sang phải. Số $\binom nk$ là số tổ hợp chập $k$ của $n$, nó đếm các danh sách ấy. Dấu $(-1)^{kl}$ có được nhờ đếm số lần đổi chỗ: mỗi phần trong $l$ phần của $\beta$ phải vượt qua $k$ phần của $\alpha$, nên cần $k\cdot l$ lần đổi chỗ hai phần cạnh nhau. Khi $k=l=2$ thì có bốn lần, như với $\alpha$ của Alice. Định thức là diện tích có dấu hoặc thể tích có dấu trong tập A1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $dx\wedge dy$ | Mảnh mái có mang dấu | Đo một mảnh nằm giữa hai bước |
| Cùng một bước hai lần | Mái không có bề rộng | Tìm những số 0 khi mở ngoặc |
| Ba cái bóng | Mảnh lưới nằm nghiêng | Biết bao nhiêu nước đi qua nó |
| $k$-dạng | Các viên gạch, trước mỗi viên một con số | Cộng dồn trên đường, trên mặt và trong không gian |
| Số loại | $1,3,3,1$ | Biết khi nào vẽ được một dạng thành mũi tên |
| Tích ngoài | Mở ngoặc mà giữ thứ tự | Ghép dạng lớn từ những dạng nhỏ |

## Thử nghĩ xem

1. Hai bước là $(1;2;3)$ và $(0;1;-1)$. Kẻ $dx\wedge dz$ đáp bao nhiêu? Nó không nhìn hướng nào?
2. Hãy mở ngoặc: $(dx+2\,dy)\wedge(3\,dx-dy)$.
3. Khi có năm hướng thì có bao nhiêu loại 3-dạng, và vì sao số loại 2-dạng cũng đúng bằng thế?

::: {.answers}
**Lời giải.** 1. Nó đọc $(1;3)$ và $(0;-1)$, rồi đáp $1\cdot(-1)-3\cdot0=-1$. Nó không nhìn hướng thứ hai, hướng bắc. 2. Còn lại $-dx\wedge dy$ và $6\,dy\wedge dx=-6\,dx\wedge dy$, cộng lại là $-7\,dx\wedge dy$. 3. Có $\binom53=10$ loại. Ai chọn ba trong năm hướng thì để lại hai hướng, nên mỗi cách chọn ba ứng với đúng một cách chọn hai.
:::

## Ghi chú lịch sử

**Hệ bậc hai.** Hermann Grassmann là thầy giáo phổ thông. Năm 1844 ông xuất bản một cuốn sách về "lý thuyết mở rộng", tiếng Đức là *Ausdehnungslehre*. Trong đó ông cho các phần tử chạy qua những phép biến đổi: "nếu áp dụng hai quy tắc biến đổi khác nhau" thì các phần tử tạo thành "một hệ bậc hai", thêm quy tắc thứ ba thì được hệ bậc ba. Möbius không hiểu ý nghĩa của việc này và từ chối viết bài điểm sách. Cuốn sách hầu như bị bỏ quên, và bản viết lại năm 1862 cũng chẳng khá hơn. Về sau, các phương pháp ấy sống lại, trong số những người dùng chúng có Élie Cartan.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Günter Grassmann", MacTutor History of Mathematics.*
