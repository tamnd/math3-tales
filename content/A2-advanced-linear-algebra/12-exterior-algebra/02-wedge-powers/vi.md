---
title: Sáu mặt của chiếc hộp bốn cạnh
form: 2
quote: "Mặt này để lên trên. Mặt kia cũng để lên trên. Còn mặt thứ ba thì chúng tôi không rõ."
by: "Tờ giấy dán trên vách thang máy"
---

Chiếc hộp nằm lại trong thang máy đến tận trưa, vì xoay cách nào cũng thừa ra một cạnh. Một chiếc hộp bình thường có ba cạnh ở mỗi góc, một cạnh sang trái, một cạnh sang phải, một cạnh lên trên. Chiếc này có bốn, và cả bốn độc lập tuyến tính, tức là không cạnh nào ghép được từ ba cạnh kia. Trên hộp buộc một tấm thẻ: *Hộp bốn cạnh. Gửi cho Số Tám. Xin đừng vẽ.*

Bác gác kho chẳng thiết gì chuyện vẽ. Bác chỉ muốn cất nó đi. Hộp được gửi đến dưới dạng tháo rời, gồm những tấm căng trên hai cạnh, mà trong phòng bưu kiện thì mỗi loại tấm phải có một ngăn riêng. Vì thế bác chỉ hỏi đúng một câu: cần mấy ngăn? Alice và Oliver ngồi xuống bậu cửa thang máy. Hai bạn sờ được từng cạnh một, nhưng không lúc nào nhìn thấy cả bốn cạnh cùng một lúc.

Làm sao đếm được các tấm của một thứ mà không ai vẽ nổi?

![Hình 1. Chiếc hộp trong thang máy. Hình chỉ vẽ tấm thẻ, đúng như lời dặn trên thẻ.](figs/01-vi.svg)

## Chọn hai trong bốn

Đánh số các cạnh là $1,2,3,4$. Mỗi tấm cần hai cạnh. Cạnh đầu có $4$ cách chọn, cạnh sau còn $3$ cách, vậy là $4\cdot3=12$. Nhưng tấm $21$ cũng là tấm $12$ đưa vào từ phía bên kia, mà hôm thứ Hai ta đã thấy việc đó chỉ làm đổi dấu. Vậy trong mười hai chỉ còn một nửa.

$$12,\quad13,\quad14,\quad23,\quad24,\quad34$$

Có $6$ loại. Bác gác kho rất hài lòng. Bác bảo hộp nào mà chẳng có sáu mặt, chuyện ấy ai cũng biết, vậy ra đây vẫn là một chiếc hộp đàng hoàng.

![Hình 2. Bốn cạnh vẽ thành bốn chấm. Mỗi đường nối hai chấm là một loại tấm.](figs/02-vi.svg)

Phải nói lại cho bác rõ thì cũng hơi tội. Sáu mặt của chiếc hộp bình thường thật ra chỉ có ba loại, mỗi loại hai mặt, một mặt trước và một mặt sau. Với ba cạnh thì các cặp là $12$, $13$ và $23$. Trong chiếc hộp bốn cạnh, mỗi loại có mặt bốn lần, vì mỗi cạnh trong hai cạnh không dùng đến có thể ở điểm đầu hoặc ở điểm cuối. Vậy hộp này có $24$ mặt, và bác gác kho đành phải tin vào từng mặt một.

| Số cạnh ở một góc | Số loại tấm | Mỗi loại | Số mặt |
|---:|---:|---:|---:|
| 3 | 3 | 2 | 6 |
| 4 | 6 | 4 | 24 |

## Đặt tên cho một tấm

Tấm căng trên $e_1$ và $e_2$ cần một cái tên nói rõ đó là những cạnh nào và theo thứ tự nào. Giáo sư Abel viết $e_1\wedge e_2$ lên ngăn đầu tiên. Phép ghép này gọi là **tích ngoài**, và dấu $\wedge$ trông như một mái nhà nhỏ chưa có nhà ở dưới. Nó nghe theo đúng hai điều mong muốn hôm thứ Hai, ngoài ra không theo điều nào khác. Nó công bằng với từng cạnh, tức là tuyến tính theo từng cạnh, và bằng $0$ khi hai cạnh bằng nhau. Do đó $e_2\wedge e_1=-e_1\wedge e_2$.

Nhưng phần lớn các tấm đâu có nằm gọn trên hai cạnh nào trong số đó. Chúng nằm chếch. Hãy lấy một tấm trong không gian ba chiều với

$$u=e_1+2e_2=(1,2,0),\qquad v=e_2+3e_3=(0,1,3).$$

Tích ngoài công bằng, nên ta được phép tách cả hai tổng. Có bốn mảnh, trong đó một mảnh có hai cạnh bằng nhau.

| $\wedge$ | $e_2$ | $3e_3$ |
|---|---|---|
| $e_1$ | $e_1\wedge e_2$ | $3\,e_1\wedge e_3$ |
| $2e_2$ | $2\,e_2\wedge e_2=0$ | $6\,e_2\wedge e_3$ |

$$u\wedge v=1\,e_1\wedge e_2+3\,e_1\wedge e_3+6\,e_2\wedge e_3$$

Vậy tấm chếch ấy là pha trộn của ba loại, và ba con số mô tả nó: $1,3,6$. Đó là **nhãn** của tấm. Thậm chí có thể nhìn thấy ba con số này. Hãy đưa tấm ấy vào góc phòng rồi chiếu đèn thẳng từ trên xuống. Bóng trên sàn có diện tích có dấu là $1$. Trên hai bức tường, bóng có diện tích $3$ và $6$. Lý do rất ngắn: ánh đèn từ trên xuống bỏ quên tọa độ thứ ba, nên $u$ và $v$ chỉ còn $(1,2)$ và $(0,1)$. Quy tắc trong bìa sổ của bác gác kho cho $1\cdot1-2\cdot0=1$. Với hai bức tường thì bỏ tọa độ thứ hai hoặc thứ nhất, rồi tính y như vậy.

![Hình 3. Tấm có hai cạnh (1, 2, 0) và (0, 1, 3) trong góc phòng, cùng ba cái bóng. Diện tích có dấu của ba bóng chính là nhãn.](figs/03-vi.svg)

Các nhãn cộng được với nhau, từng số một, và nhân được với một số. Vậy chúng là những vector, mỗi vector gồm ba số. Không gian của mọi nhãn dành cho tấm gọi là **lũy thừa ngoài bậc hai** của $V$, viết là $\Lambda^2V$. Chữ "ngoài" ở đây chỉ là tên gọi có từ xưa, không dính gì đến mặt ngoài của chiếc hộp. Với không gian ba chiều, $\Lambda^2V$ có số chiều $3$. Với bốn cạnh, số chiều là $6$. Đừng nghĩ rằng thứ gì trong đó cũng là một tấm. Mỗi vector của $\Lambda^2V$ là một tổng của nhiều tấm, và có khi không một tấm đơn lẻ nào thay được cho cả tổng.

## Một nhãn cho mọi đồng hồ đo

Oliver thấy bày vẽ như thế cho vài mảnh đồng thì phiền quá. Cần gì thì đo nấy, đặt tên cho tấm làm chi?

Câu trả lời treo trên tường Xưởng Tối, dưới dạng những chiếc đồng hồ đo. Có chiếc cho biết tấm che tối bao nhiêu sàn nhà. Có chiếc cho biết tấm chắn được bao nhiêu gió lùa. Chiếc thứ ba thì nhiều năm nay chưa ai hiểu nó đo cái gì. Nhưng hễ một chiếc công bằng với từng cạnh và chỉ số $0$ khi hai cạnh bằng nhau thì nó là một quy tắc thay phiên $f$, và nó cũng tách tấm ra được như ta vừa làm:

$$f(u,v)=1\cdot f(e_1,e_2)+3\cdot f(e_1,e_3)+6\cdot f(e_2,e_3).$$

Các số $1,3,6$ là của tấm, dùng đồng hồ nào cũng vậy. Phần của chiếc đồng hồ chỉ là ba giá trị ở ba loại tấm.

| Đồng hồ đo | Ở $e_1\wedge e_2$ | Ở $e_1\wedge e_3$ | Ở $e_2\wedge e_3$ | Với nhãn 1, 3, 6 nó chỉ |
|---|---:|---:|---:|---|
| Sàn bị che tối | 1 | 0 | 0 | $1$ |
| Gió lùa | 2 | 0 | 1 | $2\cdot1+1\cdot6=8$ |
| Chiếc thứ ba | 0 | −1 | 1 | $-3+6=3$ |

![Hình 4. Nhãn chỉ viết một lần. Mỗi đồng hồ nhân nhãn với ba giá trị của riêng nó rồi cộng lại.](figs/04-vi.svg)

Vậy chỉ cần đo tấm một lần, viết nhãn, rồi muốn gửi tấm đồng đi đâu cũng được. Mọi quy tắc thay phiên, kể cả những quy tắc chưa ai nghĩ ra, đều đọc được cái nhãn này, và đọc theo cách tuyến tính. Lũy thừa ngoài sinh ra là để làm việc ấy: nó biến những quy tắc hai cạnh khó chịu thành những quy tắc tuyến tính nhận một cái nhãn, tức là các phiếm hàm tuyến tính quen thuộc ở Chương 3.

Bây giờ cũng có thể yên tâm rằng không ngăn nào thừa. Đồng hồ đo sàn chỉ số $1$ ở loại thứ nhất và số $0$ ở hai loại kia. Vậy loại thứ nhất không thể pha từ hai loại còn lại, và loại nào cũng có một chiếc đồng hồ như thế của riêng mình.

## Oliver mang đến năm tấm

Buổi chiều, Oliver sang xưởng thợ rồi trở về, tay cắp năm tấm tôn. Tất cả cắt từ tôn phẳng, theo những cạnh nằm trong mặt phẳng, và không tấm nào xiên giống tấm nào. Cậu xin bác gác kho năm ngăn mới.

| Tấm | Cạnh đầu | Cạnh sau | Nhãn |
|---:|---|---|---:|
| 1 | $(2,1)$ | $(1,3)$ | 5 |
| 2 | $(1,0)$ | $(0,1)$ | 1 |
| 3 | $(3,0)$ | $(1,2)$ | 6 |
| 4 | $(0,2)$ | $(1,1)$ | −2 |
| 5 | $(1,2)$ | $(2,4)$ | 0 |

Trong mặt phẳng chỉ có hai cạnh để chọn, mà chọn hai trong hai thì chỉ có một cách. Vậy nhãn của mỗi tấm chỉ là một con số, và cả năm tấm nằm chung một ngăn. Độ xiên mới chưa phải là loại mới. Còn tấm thứ năm thì chẳng phải là tấm, vì cạnh sau của nó gấp đôi cạnh đầu. Bác gác kho nheo mắt ngắm dọc theo nó, nhận ra đó là một sợi dây thép, và dùng luôn để treo mũ.

![Hình 5. Năm tấm của Oliver, vẽ theo đúng các cạnh. Tấm nào cũng là một bội của viên gạch, nên một ngăn là đủ.](figs/05-vi.svg)

## Cả cái giá

Hai cạnh làm thành một tấm, vậy ba cạnh làm thành một chiếc hộp, và bốn cạnh làm thành cả bưu kiện. Với $k$ cạnh, ta viết $\Lambda^kV$, gọi là lũy thừa ngoài bậc $k$, và mỗi cách chọn $k$ cạnh cho một loại. Chọn ba trong bốn cạnh thì có $4$ cách, vì chỉ cần nói cạnh nào ở lại. Chọn cả bốn thì có $1$ cách. Mỗi lần một cạnh thì có $4$ loại. Còn lại là bưu kiện không có cạnh nào, chỉ có $1$ loại. Đó là một con số bình thường.

| Bưu kiện dùng $k$ cạnh | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| lấy từ 2 cạnh | 1 | 2 | 1 | | |
| lấy từ 3 cạnh | 1 | 3 | 3 | 1 | |
| lấy từ 4 cạnh | 1 | 4 | 6 | 4 | 1 |

Mỗi số bằng số ngay phía trên nó cộng với số bên trái của số ấy. Hãy lấy số $6$. Nếu cạnh $4$ ở lại thì phải chọn hai trong ba cạnh kia, có $3$ cách. Nếu cạnh $4$ đi cùng thì chỉ cần thêm một cạnh, cũng có $3$ cách. Tổng của một hàng là $2^n$, vì mỗi cạnh trong $n$ cạnh đều được hỏi đúng một lần, đi hay ở. Với bốn cạnh thì tổng là $16$. Khi số cạnh lớn hơn số chiều thì giá hết ngăn. Năm cạnh trong không gian bốn chiều phụ thuộc tuyến tính, nên tích ngoài của chúng bằng $0$, cũng như ba cạnh nằm trên sàn hôm thứ Hai.

![Hình 6. Cái giá cho chiếc hộp bốn cạnh. Mỗi ngăn ghi số của những cạnh mà nó dùng.](figs/06-vi.svg)

Tấm thẻ ghi rằng hộp này gửi cho Số Tám, cỗ máy tám mặt số ở tầng đáy của Xưởng. Chọn hai trong tám cạnh thì có $8\cdot7:2=28$ cách. Vậy một tấm dành cho Số Tám có nhãn gồm $28$ số, và cả cái giá của nó có $256$ ngăn.

::: {.verse}
**Cái giá**

| Kiện không có cạnh: một ô.
| Bốn ô một cạnh, xếp cho thẳng hàng.
| Sáu ô cho tấm, xếp ngang.
| Bốn ô ba cạnh, rồi sang ô cùng.
| Cạnh nào cũng hỏi: đi không?
| Hai nhân hai mãi, xếp chồng lên nhau.
| Cộng vào, mười sáu trước sau,
| Không ô nào trống, chẳng đâu để thừa.
:::

## Con đường đã đi

![Hình 7. Từ một cặp cạnh đến cả cái giá.](figs/07-vi.svg)

Trước bữa tối, bác gác kho đóng xong cái giá. Trong lúc làm, bác không nhìn chiếc hộp lần nào. Bác nhìn bản kê. Khi tấm cuối cùng đã vào ngăn, thang máy trống trơn, bác treo tấm thẻ lên phía trên giá, mặt sau có thêm mấy dòng mới viết.

::: {.verse}
**Mặt sau tấm thẻ**

| Chẳng tay nào vẽ nổi,
| Dựng lên lại đổ nhào.
| Ghép từng đôi cạnh một,
| Sáu loại, đếm xem sao.
|
| Chỗ mắt không nhìn tới,
| Một bản kê tới nơi.
| Kê xong là biết đủ,
| Không loại nào đánh rơi.
:::

Ở dưới cùng của giá là ngăn $1234$, chỉ chứa được đúng một loại. Lúc ra về, Oliver còn vỗ vỗ lên đó. Thứ Tư, hai bạn sẽ đếm những thứ ra khỏi cỗ máy ép lớn ở gian bên cạnh. Máy ép có thể kéo giãn một tấm, lật nó lại, làm nó to ra. Nhưng với một thứ chỉ có đúng một loại, máy làm được gì?

## Bí mật toán học

> **Lũy thừa ngoài:** $\Lambda^kV$ là không gian gồm mọi tổng của các tích ngoài $v_1\wedge\cdots\wedge v_k$, mỗi tích lấy $k$ vector của $V$. Tích ngoài tuyến tính ở từng chỗ, và bằng $0$ nếu có hai vector bằng nhau.
>
> **Dùng để làm gì:** với mỗi ánh xạ $k$-tuyến tính thay phiên $f$ trên $V$, có đúng một ánh xạ tuyến tính $g$ trên $\Lambda^kV$ sao cho $f(v_1,\ldots,v_k)=g(v_1\wedge\cdots\wedge v_k)$.
>
> **Cơ sở:** nếu $e_1,\ldots,e_n$ là một cơ sở của $V$ thì các tích ngoài $e_{i_1}\wedge\cdots\wedge e_{i_k}$ với $i_1<\cdots<i_k$ là một cơ sở của $\Lambda^kV$. Số chiều của nó là số cách chọn $\binom nk$, và bằng $0$ khi $k>n$.
>
> **Tọa độ:** tọa độ của $v_1\wedge\cdots\wedge v_k$ ứng với một cách chọn $k$ cột là định thức của các cột ấy trong ma trận có các hàng $v_1,\ldots,v_k$.

Những điều này đúng trên mọi trường, với số chiều $n$ hữu hạn. Các số $\binom nk$ cộng lại bằng $2^n$. Nhưng có thật là tồn tại một không gian như thế không? Ta có thể lấy ngay các danh sách tọa độ làm vector của nó. Cách này dùng được, nhưng phải có một cơ sở. Cũng có cách dựng không cần cơ sở, bằng một không gian thương (Chương 2) của lũy thừa tensor ở Chương 11: mọi tensor có hai chỗ bằng nhau đều được coi là bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\binom42=6$ loại | Sáu đường nối bốn chấm | Đếm các tấm mà không ai vẽ được |
| $u\wedge v$ | Một tấm chếch và cái nhãn 1, 3, 6 | Viết một tấm thành pha trộn của các loại |
| Tọa độ | Ba cái bóng trong góc phòng | Tính nhãn bằng những định thức nhỏ |
| Lũy thừa ngoài | Cái giá, mỗi loại một ngăn | Cộng các tấm như cộng vector |
| Một nhãn, mọi đồng hồ | Tấm thẻ mà đồng hồ nào cũng đọc được | Biến quy tắc thay phiên thành tuyến tính |
| $1,4,6,4,1$ | Cả cái giá | Biết ngay mọi cỡ bưu kiện |

## Thử nghĩ xem

1. Từ năm cạnh có thể làm ra bao nhiêu loại hộp, mỗi hộp dùng ba cạnh? Có cần viết hết ra không?
2. Tấm có hai cạnh $(1,2,0)$ và $(1,3,3)$ mang nhãn gì? Vì sao chưa tính đã biết?
3. Trong không gian ba chiều, trên giá có bao nhiêu loại một cạnh thì có bấy nhiêu loại tấm. Trong không gian $4$ chiều có còn như vậy không? Muốn như vậy thì phải có điều gì?

::: {.answers}
**Lời giải.** 1. $10$. Chọn ba cạnh tức là chỉ ra hai cạnh ở lại, mà chọn hai trong năm thì có $5\cdot4:2=10$ cách. 2. Vẫn là $1,3,6$. Cạnh sau là $v+u$, mà $u\wedge(v+u)=u\wedge v+u\wedge u=u\wedge v$. 3. Trong không gian $4$ chiều có $4$ loại một cạnh và $6$ loại tấm. Hai số $n$ và $\frac{n(n-1)}2$ chỉ bằng nhau khi $n=3$ (hoặc $n=0$). Vậy chỉ trong không gian ba chiều người ta mới có thể lẫn một tấm với một mũi tên.
:::

## Ghi chú lịch sử

**Thế mà ông vẫn vẽ.** Năm 1880, Irving Stringham viết luận án ở Đại học Johns Hopkins về các hình đều trong không gian $n$ chiều. Ludwig Schläfli đã tìm ra các hình đều bốn chiều từ năm 1852, nên phần lớn những gì Stringham tìm được là tìm lại. Nhưng bài báo của ông là bài đầu tiên có hình minh họa các hình bốn chiều. Ông tả cả cách dựng: lấy bốn tứ diện gặp nhau ở một đỉnh, ép các mặt của chúng vào nhau từng đôi một, rồi dùng tứ diện thứ năm đậy bốn mặt còn hở. Hình nhận được có $5$ đỉnh, $10$ cạnh, $10$ tam giác và $5$ tứ diện. Đó chính là số cách chọn một, hai, ba và bốn trong năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Washington Irving Stringham", MacTutor.*

**Những bậc đi mãi không hết.** Năm 1844, Hermann Grassmann in cuốn "Lineale Ausdehnungslehre", tức lý thuyết tuyến tính về sự mở rộng. Trong đó ông dựng các không gian theo từng bậc. Mặt phẳng là một hệ bậc hai. Thêm một hướng độc lập thứ ba thì được không gian, một hệ bậc ba. Ông viết rằng trong không gian không thể đi quá ba hướng độc lập, "còn trong lý thuyết thuần túy về sự mở rộng, số hướng có thể tăng đến vô hạn". Möbius không thấy lý thuyết ấy để làm gì và từ chối viết bài điểm sách, còn cuốn sách thì hầu như chẳng ai để ý. Chiếc hộp của bác gác kho đòi đúng cái bậc thứ tư.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Günter Grassmann", MacTutor.*
