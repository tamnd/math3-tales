---
title: Cú đẩy không ai đọc được
form: 2
quote: "Đồng hồ 212 chỉ số 0 đã ba mươi năm nay. Hoặc bên trong mọi sự đều ổn, hoặc chính nó đã qua đời. Tôi ghi: 0."
by: "Lời ghi trong sổ của bác ghi số"
---

Ở cuối gian hầm sâu nhất của Xưởng Tối có một bức tường, và trên tường treo bốn trăm chiếc đồng hồ đo bằng đồng thau. Chúng là của đủ loại máy trong xưởng. Chưa ai nhìn thấy cả bốn trăm chiếc cùng một lúc, vì ánh đèn chỉ soi được chừng ba bước chân, mà bức tường thì cao như vách nhà thờ. Tối nào bác ghi số cũng vác thang và kẹp sổ đến đây. Bác trèo lên, nhìn mặt số, đọc to một con số, ghi vào sổ, rồi trèo sang chiếc bên cạnh. Bác ăn lương theo từng con số, nên không phí lời vào việc gì khác.

Trước bức tường là một cỗ máy có hai tay gạt. Giáo sư Abel dẫn Alice và Oliver xuống để đẩy thử, và Oliver xung phong. Lần đầu, cậu đẩy mỗi tay gạt lên một nấc. Tít trên cao, bác ghi số nhìn đồng hồ số 19 rồi đọc: "Ba." Oliver kéo hai tay gạt về chỗ cũ và lần này chỉ đẩy tay trái, ba nấc liền. "Ba," bác lại đọc. Lần cuối, cậu đẩy tay trái lên hai nấc và kéo tay phải lùi một nấc. Cả cỗ máy rung lên bần bật. Bồ hóng trên trần rơi lả tả, còn chiếc mũ của giáo sư văng khỏi đầu, lăn tuốt vào gầm nồi hơi.

"Số không," bác ghi số đọc, rồi viết: *0, không có gì xảy ra*.

Oliver nhìn chiếc mũ, rồi nhìn đồng hồ. Một cú đẩy làm bay cả mũ giáo sư, sao đồng hồ lại không hay biết? Và nếu đến thế mà nó còn không thấy, thì rốt cuộc nó thấy gì?

## Chỉ cần hai cú đẩy

Một **cú đẩy** là một cặp số: số nấc của tay gạt trái và số nấc của tay gạt phải, đếm từ vị trí nghỉ. Kéo lùi thì mang dấu trừ. Tay gạt cũng dừng được ở giữa hai nấc, nên có cả nửa nấc và một phần ba nấc. Vậy cú đẩy thứ ba của Oliver là $(2;\ -1)$.

![Hình 1. Cỗ máy có hai tay gạt, phía trên là đồng hồ số 19. Cả hai tay gạt đang ở nấc 1.](figs/01-vi.svg)

Alice muốn biết đồng hồ số 19 tính theo quy tắc nào, mà thử hết mọi cú đẩy thì biết bao giờ mới xong. Cô bé bèn thử những cú nhỏ nhất. Cô chỉ đẩy tay trái một nấc: đồng hồ chỉ 1. Cô chỉ đẩy tay phải một nấc: đồng hồ chỉ 2. Từ đó trở đi Alice tính trước, còn Oliver đẩy để kiểm tra.

| Cú đẩy | Ghép từ đâu | Alice tính | Đồng hồ 19 chỉ |
|---|---|---:|---:|
| $(1;\ 1)$ | trái một lần, phải một lần | $1+2$ | 3 |
| $(3;\ 0)$ | trái ba lần | $1+1+1$ | 3 |
| $(2;\ -1)$ | trái hai lần, phải lùi một lần | $1+1-2$ | 0 |
| $(2;\ 2)$ | cú đẩy $(1;\ 1)$ làm hai lần | $3+3$ | 6 |

Vậy với cú đẩy $(x;\ y)$, đồng hồ chỉ $x+2y$. Chỉ hai lần thử mà Alice biết được như thế, là nhờ đồng hồ có hai nết tốt. Nối hai cú đẩy thành một, nó chỉ đúng tổng của hai số chỉ. Nhân một cú đẩy lên $c$ lần, số chỉ cũng được nhân lên $c$ lần. Ta sẽ nói gọn là đồng hồ *công bằng* với phép cộng và phép nhân lên. Hai nết ấy có sẵn từ lúc người thợ lắp đồng hồ, và ở đây ta tin lời người thợ.

Một dụng cụ có đủ hai nết ấy gọi là một **phiếm hàm tuyến tính**. Người ta đặt tên cho nó bằng một chữ cái Hy Lạp, chẳng hạn $\varphi$ (đọc là "phi"). Nếu $v$ là một cú đẩy thì $\varphi(v)$ là con số mà đồng hồ chỉ ra, và hai nết tốt được viết là $\varphi(u+v)=\varphi(u)+\varphi(v)$ và $\varphi(cv)=c\,\varphi(v)$. Hai con số của đồng hồ 19 có thể viết thành một hàng, rồi nhân hàng ấy với cú đẩy như trong mọi phép nhân ma trận:

$$\varphi(x;\ y)=\begin{pmatrix}1&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=x+2y$$

Máy có mười tay gạt thì cũng vậy. Bạn đẩy riêng từng tay một nấc, viết mười số chỉ thành một hàng, thế là biết đồng hồ sẽ nói gì với mọi cú đẩy.

## Mũi tên không hề có

Oliver tìm được một mẩu phấn. "Hai con số là 1 và 2," cậu bảo. "Thế thì đồng hồ 19 chính là cú đẩy $(1;\ 2)$." Cậu vẽ một mũi tên lên tường và đề số *19* bên cạnh.

Trông cũng có lý, vì cả hai đều là cặp số. Nhưng cú đẩy là việc ta làm được: nó dời hai tay gạt đi. Đồng hồ thì chẳng dời được gì. Nó chờ một cú đẩy đến rồi cho ra một con số. Nói cách khác, nó là một hàm số trên không gian các cú đẩy, chứ không nằm trong số các cú đẩy.

Giáo sư lấy một chiếc giũa ra để chỉ cho hai bạn thấy chỗ khác nhau. Ông giũa thêm những khấc mới vào giữa các khấc cũ của tay gạt phải, thế là tay phải có nửa nấc. Cỗ máy vẫn vậy, các cú đẩy và đồng hồ cũng vẫn vậy, chỉ cách đếm là mới. Cú đẩy $(1;\ 1)$ bây giờ phải viết là $(1;\ 2)$, vì một nấc cũ bên phải bằng hai nửa nấc. Còn đồng hồ 19 thì sao? Mỗi nửa nấc bên phải chỉ làm kim nhích thêm 1 chứ không phải 2. Vậy hàng số của nó bây giờ là $(1\ \ 1)$, và với cú đẩy của chúng ta nó chỉ $1\cdot1+1\cdot2=3$, y như trước.

![Hình 2. Cùng một cú đẩy, cùng một đồng hồ, đếm bằng nấc và đếm bằng nửa nấc. Bên phải, con số của cú đẩy tăng gấp đôi, còn con số của đồng hồ giảm một nửa.](figs/02-vi.svg)

Nếu là một cú đẩy, mũi tên của Oliver đã phải thành $(1;\ 4)$ như mọi cú đẩy khác, vì con số bên phải tăng gấp đôi. Con số của đồng hồ lại nhỏ đi. Mới đổi thang đo một chút mà mũi tên và đồng hồ đã đi hai ngả. Đi chợ cũng thế: ai ghi cân nặng bằng gam thay cho ki-lô-gam thì con số trong giỏ lớn gấp một nghìn lần, còn giá của một gam nhỏ đi một nghìn lần, và số tiền phải trả vẫn y nguyên. Giỏ hàng là cú đẩy, bảng giá là đồng hồ, và chưa ai mang bảng giá về nấu canh.

## Đồng hồ nhìn thấy những đường thẳng

Không vẽ đồng hồ thành mũi tên thì vẽ thành gì? Ta hãy đánh dấu mọi cú đẩy khiến đồng hồ 19 chỉ số 3. Đó là $(1;\ 1)$, $(3;\ 0)$, $(5;\ -1)$ và mọi cú khác nằm trên đường thẳng đi qua ba điểm ấy, $x+2y=3$. Những cú đẩy có số chỉ 2 nằm trên một đường khác, những cú có số chỉ 0 lại nằm trên một đường khác nữa. Các đường ấy song song, và từ số nguyên này sang số nguyên kế tiếp, khoảng cách đều bằng nhau. Chồng đường thẳng ấy chính là chân dung của đồng hồ. Mỗi cú đẩy bắt đầu từ $(0;\ 0)$, trên đường số 0. Muốn đọc một cú đẩy, bạn đếm các đường từ đó đến đầu mũi tên, kể cả đường mà mũi tên dừng lại. Mũi tên dừng đúng giữa đường số 3 và đường số 4 thì số chỉ là $3\frac12$. Mũi tên đi sang phía bên kia đường số 0 thì con số mang dấu trừ.

![Hình 3. Đồng hồ 19 là một chồng đường thẳng. Hai cú đẩy (1; 1) và (3; 0) cùng dừng ở đường số 3. Cú đẩy (2; −1) nằm dọc theo đường số 0 và không cắt qua đường nào.](figs/03-vi.svg)

Chuyện chiếc mũ thế là có lời giải. Cú đẩy $(2;\ -1)$ chạy dọc theo đường số 0. Nó mạnh thật, nhưng chẳng bao giờ sang tới một đường khác, nên đồng hồ 19 không có gì để đếm. Đồng hồ phân biệt được hai cú đẩy khi và chỉ khi chúng dừng ở hai đường khác nhau. Với $(1;\ 1)$ và $(3;\ 0)$, nó cho cùng một số, và hiệu của chúng là $(3;\ 0)-(1;\ 1)=(2;\ -1)$, đúng cú đẩy mà nó không nhìn thấy.

Những cú đẩy có số chỉ 0 họp thành một thứ bạn đã quen từ bài ánh xạ tuyến tính: đó là **hạt nhân** của $\varphi$. Ở đây hạt nhân là một đường thẳng trong mặt phẳng, tức là kém mặt phẳng một chiều. Kém hơn nữa thì không được, vì mọi điều đồng hồ nói ra chỉ gói trong một con số. Mặt khác, đồng hồ nào đã có lần rời số 0, dù nhờ một cú đẩy thôi, thì số nào kim cũng trỏ tới được. Cú $(1;\ 1)$ cho 3, nên $\frac13$ cú ấy cho 1, và $\frac73$ cú ấy cho 7. Ở Chương 2 ta đã nhìn dọc theo một đường thẳng, và những cú đẩy chỉ hơn kém nhau một đoạn của đường ấy thì có chung một cái bóng. Bây giờ ta nhìn dọc theo hạt nhân. Mọi cú đẩy trên đường số 3 có chung một bóng, mọi cú trên đường số 4 có chung một bóng khác, và mỗi bóng mang một con số riêng. Một con số là đủ để gọi tên một cái bóng, và vì thế người ta nói hạt nhân có **đối chiều** 1.

::: {.verse}
**Đồng hồ mười chín**

| Đẩy sao rung cả gian nhà,
| Mũ văng, bụi đổ, tôi là số không.
| Dọc theo đường kẻ chạy rông,
| Dù đi nghìn dặm, tôi trông thấy gì?
|
| Nhẹ như chuột nhắt bước đi,
| Cắt qua một vạch, tức thì kim lên.
| Hỏi tôi ai đẩy, tôi quên,
| Bao nhiêu vạch cắt, tôi liền báo ngay.
:::

## Bức tường cũng là một không gian

Phía sau tường, có thể nối dây từ hai đồng hồ vào chung một mặt số, và mặt số ấy sẽ chỉ tổng của hai số. Đồng hồ $\alpha$ chỉ xem tay gạt trái, tức là $x$. Đồng hồ $\beta$ chỉ xem tay gạt phải, tức là $y$. Nối lại, ta được đồng hồ $x+y$. Cũng có thể lắp thêm bánh răng cho kim quay xa gấp đôi. Dụng cụ mới làm ra theo cách ấy vẫn giữ đủ hai nết tốt:

$$(\varphi+\psi)(v)=\varphi(v)+\psi(v),\qquad (c\,\varphi)(v)=c\cdot\varphi(v)$$

Vậy là đồng hồ cũng cộng được với nhau và cũng nhân lên được, đúng điều người ta đòi hỏi ở các phần tử của một không gian vector. Vector 0 của không gian này là chiếc đồng hồ có kim bị đóng đinh ở số 0. Tất cả các phiếm hàm tuyến tính trên không gian $V$ họp thành **không gian đối ngẫu** $V^{*}$ (đọc là "V sao"). Với cỗ máy hai tay gạt, đó là tất cả các hàng $(a\ \ b)$. Đồng hồ 19 bằng $\alpha+2\beta$ và là một phần tử của không gian ấy. Nó là vector của $V^{*}$, nhưng vẫn không phải vector của $V$. "Đối ngẫu" nghĩa là đi thành đôi: mỗi không gian các cú đẩy sánh đôi với một không gian các đồng hồ.

![Hình 4. Bên trái: x có các đường đứng, y có các đường ngang, và các đường của tổng x + y đi qua các góc ô. Bên phải: bản gấp đôi của đồng hồ 19 có mọi đường, cả đường xanh lẫn đường đứt nét ở giữa, nên khoảng cách giữa các đường còn một nửa.](figs/04-vi.svg)

Nửa bên phải của hình có một điều hơi lạ. Mũi tên gấp đôi thì dài ra. Đồng hồ gấp đôi thì dày lên: các đường nằm sát nhau hơn, nên cùng một cú đẩy mà cắt qua số đường nhiều gấp đôi.

## Thứ gì được treo lên tường?

Oliver bắt đầu thấy đâu đâu cũng là đồng hồ, và thứ gì cậu cũng đòi treo lên. Giáo sư đem từng thứ ra thử với hai nết tốt.

| Không gian | Dụng cụ | Có phải phiếm hàm tuyến tính không? |
|---|---|---|
| Cú đẩy $(x;\ y)$ | $x+1$ | Không. Chưa ai đẩy mà đã chỉ 1, và đẩy gấp đôi thì số chỉ không gấp đôi |
| Cú đẩy $(x;\ y)$ | $xy$ | Không. $(1;\ 1)$ cho 1, còn cú gấp đôi $(2;\ 2)$ cho 4 |
| Công thức, tức là đa thức, chẳng hạn $p=1+3t+2t^2$ | giá trị tại một chỗ, chẳng hạn $p(2)=15$ | Có. Giá trị của tổng bằng tổng các giá trị |
| Công thức | diện tích dưới đường cong từ 0 đến 1 | Có. Diện tích cộng được với nhau, phần nằm dưới trục mang dấu trừ |
| Công thức | bình phương của giá trị tại 0 | Không. Với $2p$ được 4, với $p$ được 1 |
| Tấm biển, tức là ma trận vuông | vết, tổng các số trên đường chéo chính | Có |
| Tấm biển có từ hai hàng trở lên | định thức | Không. Với $2$ hàng, tấm biển gấp đôi thì định thức gấp bốn |

Các con số ở đây lấy từ một trường $F$. Chúng có thể là giờ trên chiếc đồng hồ chỉ có năm giờ, nơi mà ở Chương 1 ta đã thấy vẫn cộng, nhân và chia được. Phiếm hàm tuyến tính bao giờ cũng là một ánh xạ tuyến tính từ $V$ vào $F$. Riêng với diện tích dưới đường cong và bức vẽ có các đường cách đều, ta dùng số thực, vì mặt đồng hồ năm giờ không có cả hai thứ ấy.

Thật ra bạn đã gặp đồng hồ từ lâu mà không biết. Mỗi phương trình trong một hệ phương trình tuyến tính là một lời đặt hàng số chỉ. "$x+2y=3$ và $x-y=0$" có nghĩa là: hãy tìm cú đẩy làm đồng hồ 19 chỉ 3 và làm một đồng hồ khác chỉ 0. Mỗi đồng hồ cho phép một đường thẳng. Chỗ hai đường cắt nhau làm cả hai cùng vừa lòng.

![Hình 5. Hai đồng hồ, hai đường thẳng, một cú đẩy. Trên một đường, đồng hồ 19 chỉ 3. Trên đường kia, đồng hồ x − y chỉ 0. Chúng cắt nhau tại (1; 1).](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ chiếc mũ rơi đến không gian của những đồng hồ.](figs/06-vi.svg)

Bác ghi số ở trên thang đã nghe hết. Trong dòng *0, không có gì xảy ra*, bác gạch đi mấy chữ, và giờ trong sổ còn lại: *0*.

::: {.verse}
**Số 0 nói gì**

| Số không chẳng bảo: "Bình yên",
| Cũng không dám nói: "Khắp miền vắng tanh".
| Nó thưa một tiếng rành rành:
| "Đường tôi chẳng cắt, tôi đành báo không."
:::

Một đồng hồ không đủ để biết trọn một cú đẩy. Ở hình cuối, hai chiếc là đủ, nhưng ta phải dò tìm chỗ hai đường xiên cắt nhau. Liệu có thể chế ra hai đồng hồ khéo đến mức mỗi chiếc chỉ trông đúng một thứ, còn thứ kia để hàng xóm lo?

## Bí mật toán học

> **Phiếm hàm tuyến tính.** Cho $V$ là không gian vector trên trường $F$. Một phiếm hàm tuyến tính trên $V$ là một ánh xạ tuyến tính $\varphi:V\to F$. Nghĩa là $\varphi(u+v)=\varphi(u)+\varphi(v)$ và $\varphi(cv)=c\,\varphi(v)$ với mọi $u,v$ thuộc $V$ và mọi $c$ thuộc $F$.
>
> **Không gian đối ngẫu.** Các phiếm hàm tuyến tính trên $V$, với $(\varphi+\psi)(v)=\varphi(v)+\psi(v)$ và $(c\varphi)(v)=c\,\varphi(v)$, tạo thành một không gian vector trên $F$. Nó được gọi là không gian đối ngẫu $V^{*}$.
>
> **Viết thành hàng.** Trên $F^n$, mọi phiếm hàm tuyến tính có dạng $\varphi(x_1;\dots;x_n)=a_1x_1+\dots+a_nx_n$. Số $a_j$ là giá trị của $\varphi$ tại $e_j$, vector có số 1 ở vị trí $j$ và số 0 ở mọi vị trí khác.
>
> **Hạt nhân.** Nếu $\varphi$ khác phiếm hàm 0 thì nó nhận mọi giá trị trong $F$, và $V/\ker\varphi\cong F$. Vì vậy hạt nhân của nó có đối chiều 1.

Ký hiệu $\varphi:V\to F$ đọc là "phi nhận một vector và trả ra một số". $\ker\varphi$ là tập hợp mọi $v$ có $\varphi(v)=0$. $V/\ker\varphi$ là không gian thương của Chương 2, không gian của những cái bóng dọc theo hạt nhân, còn dấu $\cong$ nói rằng một ánh xạ tuyến tính ghép hai không gian với nhau vừa khít, một đối một.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phiếm hàm tuyến tính | Đồng hồ đối xử công bằng với phép cộng | Lấy một con số ra khỏi một vector |
| Hàng số | Đẩy riêng từng tay gạt một nấc | Biết đồng hồ chỉ sau vài lần thử |
| Đường mức | Chồng đường thẳng song song | Thấy những cú đẩy nào trông giống nhau |
| Hạt nhân | Đẩy dọc theo đường số 0 thì mũ bay | Biết đồng hồ bỏ sót những gì |
| Không gian đối ngẫu | Hai đồng hồ nối chung một mặt số | Cộng và nhân các đồng hồ |
| Là hàm số, không phải vector | Bảng giá và giỏ hàng | Khỏi lẫn hai không gian khi đổi thang đo |

## Thử nghĩ xem

1. Một đồng hồ chỉ 5 khi riêng tay gạt trái lên một nấc, và chỉ $-1$ khi riêng tay phải lên một nấc. Với cú đẩy $(2;\ 3)$ nó chỉ bao nhiêu? Hãy tìm một cú đẩy mà nó không nhìn thấy.
2. Với các công thức $p$ có bậc không quá 2, cái nào là phiếm hàm tuyến tính: $p(0)+p(1)$, hay $p(0)\cdot p(1)$, hay giá trị lớn nhất của $p$ trong khoảng từ 0 đến 1?
3. Hai đồng hồ có chung đường số 0. Với cú đẩy $(1;\ 1)$, một chiếc chỉ 3 và chiếc kia chỉ 12. Hai chiếc ấy liên quan với nhau thế nào?

::: {.answers}
**Lời giải.** 1. Nó chỉ $5\cdot2-1\cdot3=7$. Cú đẩy $(1;\ 5)$ cho $5-5=0$, và mọi bội của cú ấy cũng vậy. 2. Chỉ cái đầu tiên. Tích bằng 1 với công thức $p=1$ và bằng 4 với $2p$. Giá trị lớn nhất thì hỏng khi $c=-1$: với $p=t$ nó là 1, còn với $-t$ nó là 0 chứ không phải $-1$. 3. Chiếc thứ hai gấp bốn lần chiếc thứ nhất. Hãy lấy chiếc thứ hai trừ đi bốn lần chiếc thứ nhất. Đồng hồ mới chỉ 0 trên đường số 0, và chỉ 0 cả với $(1;\ 1)$, một cú đẩy nằm ngoài đường ấy. Từ những cú đẩy này ghép được mọi cú đẩy, nên đồng hồ mới bị đóng đinh ở số 0.
:::

## Ghi chú lịch sử

**Ai đặt cái tên này?** Đầu thế kỷ hai mươi, người ta cần một cái tên cho loại hàm nuốt vào cả một hàm số rồi trả ra một con số. Vito Volterra, người Ý, gọi chúng là "hàm của các đường". MacTutor viết rằng nhà toán học Pháp Jacques Hadamard đưa ra từ *functional*, tiếng Việt là phiếm hàm, và những bài giảng về phép tính biến phân ông in năm 1910 đã góp phần đặt nền cho giải tích hàm. Bộ sưu tập của Jeff Miller về những lần đầu xuất hiện của các từ toán học thì dè dặt hơn. Năm 1906, Maurice Fréchet, một học trò của Hadamard, nhường công ấy cho thầy. Nhưng trong bài báo mà ông dẫn ra, từ này chỉ là tính từ, trong cụm "opération fonctionnelle". Vì vậy chưa thể nói chắc ai là người đầu tiên dùng danh từ ấy.

*Nguồn: MacTutor History of Mathematics Archive, "Jacques Hadamard", và Jeff Miller cùng các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (F)", cùng kho tư liệu.*
