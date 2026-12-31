---
title: Chiếc vòng và sao năm cánh
form: 2
quote: "Lúc tôi nằm xuống thì nó là cái vòng. Bây giờ nó là gì, không phải việc của tôi."
by: "Mèo Euclid, theo cách hiểu của bà giữ bản đồ"
---

Ai mang đến một tấm bản đồ mới, bà giữ bản đồ trả một đồng bạc. Oliver mang đến hai tấm. Một tấm là vòng năm chấm. Tấm kia là hình sao năm cánh mà chiếc vòng bỏ trống, cũng với năm chấm ấy. (Sao năm cánh không có chấm nào ở giữa, nên khác với ngôi sao của truyện 9.4.) Cậu đặt hai tấm cạnh nhau trên quầy rồi chìa tay ra.

Bà giữ bản đồ đặt xuống một đồng. Đồng thứ hai bà kẹp giữa hai ngón tay, mắt nhìn hết tấm này đến tấm kia. "Tờ giấy trên tường ghi là *mới*," bà nói. "Tấm này có mới không?" Ba mươi năm nay dân trong vịnh mang đến cho bà rất nhiều bản đồ, có người mang một tấm đến bốn lần, một lần lộn ngược, một lần vẽ thêm hoa.

Oliver chỉ vào tờ giấy. Vòng thì tròn, sao thì có cánh, trẻ con cũng phân biệt được. Nhưng căn phòng này có một luật từ trước: đồ thị là chấm và đường nối, vẽ thế nào không quan trọng. Vậy nếu không được tin vào mắt, làm sao biết hai đồ thị là một?

## Ghim đi, chỉ ở lại

![Hình 1. Hai tấm bản đồ trên quầy. Các chấm đứng cùng một chỗ, các đường nối thì khác nhau.](figs/01-vi.svg)

Bà giữ bản đồ lấy ra một tấm gỗ có nhiều lỗ, năm cái ghim và năm sợi chỉ thun. Oliver dựng chiếc vòng của mình. Ghim $1$ buộc với $2$, $2$ với $3$, $3$ với $4$, $4$ với $5$, và $5$ với $1$. Bây giờ ai cũng được rút ghim ra cắm vào lỗ khác. Chỉ có một luật: không được tháo sợi chỉ nào.

Với luật ấy, tấm bản đồ có thể thay đổi ra sao? Sợi chỉ dài ra, ngắn lại, vắt chéo qua sợi khác. Nhưng hai ghim đã buộc với nhau thì vẫn buộc với nhau, hai ghim không buộc thì vẫn không. Làm như vậy có biến được chiếc vòng thành sao năm cánh không? Bạn thử đi, bằng bút chì hoặc bằng năm đồng xu, rồi hãy đọc tiếp.

![Hình 2. Bốn hình của cùng một tấm gỗ. Ghim 2 và 3 đổi chỗ, rồi 3 và 5, rồi 4 và 5. Không sợi chỉ nào bị tháo.](figs/02-vi.svg)

Được. Trên tấm gỗ cuối cùng, chỉ của chiếc vòng làm thành sao năm cánh.

::: {.verse}
**Vòng mặc áo sao**

| Vòng khoác áo sao vào,
| Xin đồng bạc thứ hai.
| Bà chẳng nhìn tấm áo,
| Chỉ hỏi: "Ai nối ai?"
|
| Từng chấm khai láng giềng,
| Chấm nào cũng hai thôi.
| Lần theo chỉ một lượt,
| Lại về chỗ cũ rồi.
:::

## Một cái bảng thay cho đôi mắt

Tấm gỗ thì không bỏ vào phong bì gửi đi được, cái bảng thì được. Ta ghép mỗi chấm của vòng với một chấm của sao năm cánh, và không chấm nào bị ghép hai lần. Tấm gỗ cuối cùng cho biết ghép thế nào. Hãy đặt nó chồng lên sao năm cánh trong Hình 1. Ghim $2$ bây giờ đứng ở chỗ chấm $3$ của sao năm cánh, vậy $2$ ghép với $3$. Ghim $3$ đứng ở chỗ chấm $5$. Một cách ghép như thế được gọi bằng một chữ cái, ở đây là $f$, và ta viết $f(2)=3$, $f(3)=5$.

| Chấm của vòng | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| Chấm ghép với nó trên sao năm cánh | $1$ | $3$ | $5$ | $2$ | $4$ |

Tiếp theo ta đi qua từng đường nối của vòng, xem nó rơi vào đâu.

| Đường của vòng | $12$ | $23$ | $34$ | $45$ | $51$ |
|---|---|---|---|---|---|
| Hai chấm ghép với hai đầu | $13$ | $35$ | $52$ | $24$ | $41$ |

Sao năm cánh có các đường $13,24,35,14,25$, đúng năm cặp đang đứng trong bảng. Vậy đường nào cũng rơi vào một đường. Thế còn năm khoảng trống của vòng, tức là năm cặp không có đường? Năm chấm của sao năm cánh cũng làm thành mười cặp. Các đường đã chiếm năm cặp, nên khoảng trống rơi vào năm cặp còn lại, và đó chính là các khoảng trống của sao năm cánh.

Với đồ thị, "là một" có nghĩa như thế. Hai đồ thị **đẳng cấu** với nhau nếu có một cách ghép các chấm của chúng sao cho hai chấm được nối trong đồ thị thứ nhất khi và chỉ khi hai chấm ghép với chúng được nối trong đồ thị thứ hai. "Đẳng" là bằng, "cấu" là cách dựng nên. Ta viết $G\cong H$, và chính cách ghép ấy gọi là một **phép đẳng cấu**.

Đồng bạc thứ hai trở về ngăn kéo.

## Vì sao phải cả hai chiều

Oliver tìm chỗ hở trong luật, vì luật làm cậu mất một đồng bạc. Mấy chữ "khi và chỉ khi" nghe có vẻ thừa. Đường nào cũng rơi vào một đường, thế chưa đủ sao?

Lấy tấm gỗ đầy đủ, năm ghim và đủ mười sợi chỉ. Ghép chiếc vòng với nó theo cách nào cũng được. Đường nào của vòng cũng rơi vào một đường, vì ở đó chỗ nào cũng có đường. Nhưng chấm $1$ và chấm $3$ của vòng không được nối, mà hai chấm ghép với chúng thì có. Theo luật của Oliver, chiếc vòng năm sợi và tấm gỗ mười sợi sẽ là cùng một bản đồ. Vậy khoảng trống cũng phải rơi vào khoảng trống.

Chỉ cần một cách ghép thành công là đủ. Với chiếc vòng của ta, chấm $1$ ghép với chấm nào cũng được, có $5$ cách. Chẳng hạn ta ghép nó với $1$. Trên sao năm cánh, $1$ nối với $3$ và $4$, nên chấm $2$ phải ghép với $3$ hoặc $4$, và từ đó sợi chỉ tự dẫn ta đi tiếp. Vậy có $5\cdot2=10$ cách thành công trong số $5\cdot4\cdot3\cdot2\cdot1=120$ cách.

## Ba tấm gỗ

Buổi trưa có một cái thùng gửi tới, trong đó là ba tấm gỗ của ba làng. Tấm nào cũng có sáu ghim và chín sợi chỉ. Bà giữ bản đồ đặt sẵn ba đồng bạc. Sẽ cần ba đồng, hai đồng hay một đồng?

![Hình 3. Ba tấm gỗ. Hai tấm nào là cùng một bản đồ?](figs/03-vi.svg)

| Tấm gỗ | Các đường nối |
|---|---|
| Thứ nhất | $12,23,13,45,56,46,14,25,36$ |
| Thứ hai | $ux,uy,uz,vx,vy,vz,wx,wy,wz$ |
| Thứ ba | $12,23,34,45,56,16,14,25,36$ |

Oliver đã có kinh nghiệm. Cậu không nhìn, cậu đếm. Sáu chấm, sáu chấm, sáu chấm. Chín đường, chín, chín. Chấm nào cũng có bậc $3$, cả ba tấm đều thế. Mọi thứ bằng nhau, vậy là một bản đồ gửi ba lần! Cậu nhanh tay cất hai đồng bạc vào ngăn kéo, và có hơi tự hào.

Dừng ở đây một lát, bạn tự xem ba tấm gỗ đi. Oliver có đúng không?

Alice thì đi tìm những chấm đôi một nối với nhau. Trên tấm thứ nhất, $1,2,3$ là một tam giác như thế, và $4,5,6$ là một tam giác nữa. Trên tấm thứ hai cô không tìm thấy, và cũng không thể có. Đường nối ở đó chỉ chạy giữa nhóm $u,v,w$ và nhóm $x,y,z$. Lấy ba chấm bất kỳ thì có hai chấm cùng nhóm, và hai chấm ấy không được nối.

Tam giác là ba chấm với ba đường nối. Khi dời ghim, các sợi chỉ đi theo, và tam giác vẫn là tam giác. Dời ghim không làm sinh ra hay mất đi tam giác nào. Vậy tấm thứ nhất và tấm thứ hai là hai bản đồ khác nhau, và ta không phải thử dù chỉ một trong $6\cdot5\cdot4\cdot3\cdot2\cdot1=720$ cách ghép.

Còn tấm thứ ba? Nó cũng không có tam giác, nhưng điều ấy chưa chứng minh được gì. Alice nhìn vào các con số trên đường nối. Đường nào cũng có một số lẻ và một số chẵn. Có ba chấm lẻ và ba chấm chẵn, tức là $3\cdot3=9$ cặp như thế, mà tấm gỗ có chín đường. Vậy là đủ hết! Ta ghép $1,3,5$ với $u,v,w$ và ghép $2,4,6$ với $x,y,z$. Đường rơi vào đường, khoảng trống rơi vào khoảng trống. Tấm thứ hai và tấm thứ ba là cùng một bản đồ, chính là $K_{3,3}$ của truyện 9.4. Tấm thứ nhất gọi là **lăng trụ**.

![Hình 4. Tấm thứ nhất và tấm thứ ba sau khi dời ghim. Tấm thứ nhất có hai tam giác. Tấm thứ ba đứng thành hai dãy, số lẻ ở trên, và đó chính là tấm thứ hai.](figs/04-vi.svg)

Vậy có hai bản đồ, và hai làng phải chia nhau một đồng bạc. Oliver đã cất thừa một đồng, nên phải đi xin lại.

## Những con số bằng nhau nói được gì

Con số hay tính chất nào giống nhau ở mọi đồ thị đẳng cấu với nhau thì gọi là một **bất biến**. Số ghim là một bất biến, số sợi chỉ và dãy bậc cũng thế, vì ghim đi đâu thì mang chỉ của mình theo đó.

| Bất biến | Tấm thứ nhất | Tấm thứ hai | Tấm thứ ba |
|---|---:|---:|---:|
| Số chấm | 6 | 6 | 6 |
| Số đường | 9 | 9 | 9 |
| Các bậc | đều là 3 | đều là 3 | đều là 3 |
| Số tam giác | 2 | 0 | 0 |

Bất biến chỉ biết nói "không". Nếu nó khác nhau thì hai bản đồ khác nhau. Nếu nó bằng nhau thì ta chưa biết gì. Muốn nói "có", ta cần một cách ghép.

Các nhà hóa học gặp chuyện này hằng ngày. Công thức $\mathrm{C_4H_{10}}$ nói: bốn nguyên tử cacbon, mười nguyên tử hiđro. Nguyên tử cacbon có bốn đường nối, nguyên tử hiđro có một. Có hai chất khí mang công thức ấy. Chất nào cũng có $14$ chấm, $13$ đường, bốn chấm bậc $4$ và mười chấm bậc $1$. Mọi con số ấy đều khớp. Nhưng ở chất thứ nhất, bốn nguyên tử cacbon xếp thành một đường đi, còn ở chất thứ hai chúng làm thành một ngôi sao như ở truyện 9.4: một nguyên tử cacbon nối với cả ba nguyên tử kia. Đó cũng là một bất biến, vì dời ghim thì láng giềng vẫn là láng giềng, và ở đây nó khác nhau. Hai chất ấy là butan và isobutan, tính chất không giống nhau.

![Hình 5. Hai chất khí. Chấm lớn là cacbon, chấm nhỏ là hiđro. Chỉ ở bên phải mới có một nguyên tử cacbon nối với ba nguyên tử cacbon khác.](figs/05-vi.svg)

## Quyển sổ cái

Chiều xuống, bà giữ bản đồ mở quyển sổ cái, trong đó mỗi bản đồ được ghi một lần. Quyển sổ ấy có thể dày đến đâu? Với ba chấm tên $1,2,3$ ta có ba cặp, mỗi cặp hoặc được nối hoặc không. Như thế có $2\cdot2\cdot2=8$ bản đồ có tên. Bỏ tên đi thì chỉ còn $4$: không đường nào, một đường, hai đường, hoặc ba đường. Với một đường thì có ba bản đồ có tên là $12$, $13$ và $23$, nhưng dời ghim một chút là tấm này thành tấm kia. Với hai đường cũng vậy. Vậy $1+3+3+1=8$ tấm rút lại còn $4$.

![Hình 6. Tám bản đồ có tên 1, 2, 3. Trong mỗi khung là những bản đồ biến thành nhau khi dời ghim.](figs/06-vi.svg)

| Số chấm | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Bản đồ có tên | 1 | 2 | 8 | 64 | 1024 |
| Bỏ tên đi | 1 | 2 | 4 | 11 | 34 |

Hàng số trên là $2^{n(n-1)/2}$, vì mỗi cặp hoặc được nối hoặc không. Hàng số dưới thì chưa ai có công thức nào ngắn được như thế, và ở đây máy tính đã đi qua hết mọi trường hợp.

## Con đường đã đi

![Hình 7. Nói "có" bằng một cách ghép, nói "không" bằng một bất biến, và một phép đếm.](figs/07-vi.svg)

Trang cuối sổ cái, dưới tất cả các bản đồ, có mấy dòng do chính tay bà giữ bản đồ viết.

::: {.verse}
**Thứ không đi đâu cả**

| Ghim dời sang bắc sang đông,
|     Chỉ còn giữ lấy, bậc không đổi gì.
| Lệch nhau một số thôi thì
|     Hai bên hai bản, còn chi mà ngờ.
|
| Khớp nhau mọi số, xin chờ:
|     Ghép xong từng chấm bấy giờ hãy tin.
:::

Mèo Euclid ngủ cả buổi chiều trên tấm gỗ có chiếc vòng. Lúc mèo dậy, đám ghim dồn thành một đống ở mép gỗ, còn chỉ thì nằm vắt lên nhau như mì sợi. Nhìn thì không ai đoán được đó là gì, vậy mà nó vẫn là chiếc vòng. Bà giữ bản đồ định ghi nó vào sổ, rồi dừng lại, bút giơ giữa chừng. Nếu hình vẽ không nói lên điều gì, thì phải viết cái gì xuống giấy?

## Bí mật toán học

> **Đẳng cấu:** một phép đẳng cấu từ đồ thị $G$ đến đồ thị $H$ là một cách ghép $f$, cho mỗi đỉnh của $G$ một đỉnh của $H$ và dùng mỗi đỉnh của $H$ đúng một lần, sao cho với hai đỉnh khác nhau bất kỳ $u,v$ của $G$: $u$ và $v$ được nối trong $G$ khi và chỉ khi $f(u)$ và $f(v)$ được nối trong $H$. Nếu có một phép như vậy, hai đồ thị gọi là **đẳng cấu**, viết $G\cong H$.
>
> **Bất biến:** một con số hay một tính chất giống nhau ở hai đồ thị đẳng cấu bất kỳ. Số đỉnh, số cạnh, dãy bậc và số tam giác là những bất biến.
>
> **Muốn chứng minh là có:** đưa ra một cách ghép và kiểm tra mọi cặp. **Muốn chứng minh là không:** tìm một bất biến khác nhau. Chỉ riêng các bất biến bằng nhau thì không chứng minh được hai đồ thị đẳng cấu.
>
> **Có bao nhiêu đồ thị:** trên $n$ đỉnh có tên cố định, có $2^{n(n-1)/2}$ đơn đồ thị. Nếu các đồ thị đẳng cấu chỉ tính là một loại thì số loại là $1,2,4,11,34$ với $n=1$ đến $5$.

Cách ghép dùng hết mọi thứ ở cả hai bên, mỗi thứ đúng một lần, còn gọi là một **song ánh**. Nếu $G\cong H$ và $H\cong K$ thì $G\cong K$, vì ta có thể đi từ chấm ghép này sang chấm ghép kia. Còn $G\cong H$ thì cũng là $H\cong G$: cứ đọc bảng từ dưới lên.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Đẳng cấu | Ghim đi, chỉ ở lại | Nói khi nào hai bản đồ là một |
| Cách ghép | Cái bảng ghi chấm nào ghép với chấm nào | Chứng minh "có" với người lạ |
| Cả hai chiều | Chiếc vòng trong tấm gỗ đầy đủ | Nhớ rằng khoảng trống cũng quan trọng |
| Bất biến | Thứ mà mèo không làm đổi được | Chứng minh "không" mà khỏi thử 720 lần |
| Các số bằng nhau | Đồng bạc cất đi quá sớm | Đừng vội nói "có" |
| Có tên và bỏ tên | Tám bản đồ còn bốn | Biết mình đang đếm cái gì |

## Thử nghĩ xem

1. Đường đi bốn chấm và ngôi sao bốn chấm đều có ba đường nối. Chúng có đẳng cấu không?
2. Bốn chấm có tên $1,2,3,4$. Có bao nhiêu đồ thị với đúng hai đường nối, và có bao nhiêu loại?
3. Nếu hai đồ thị đẳng cấu thì hai đồ thị bù của chúng có đẳng cấu không?

::: {.answers}
**Lời giải.** 1. Không. Dãy bậc là một bất biến. Đường đi có $2,2,1,1$, ngôi sao có $3,1,1,1$. 2. Có $6$ cặp, ta chọn hai cặp: $6\cdot5/2=15$ đồ thị. Có hai loại: hai đường gặp nhau ở một chấm, hoặc không. Loại thứ hai có $3$ đồ thị, là $12$ với $34$, $13$ với $24$ và $14$ với $23$, nên loại thứ nhất có $12$. 3. Có, và dùng đúng cách ghép cũ. Nó đưa khoảng trống vào khoảng trống, mà khoảng trống chính là đường nối của đồ thị bù.
:::

## Ghi chú lịch sử

**Ba ngày mất một phương pháp.** Có phương pháp nào quyết định thật nhanh, với mọi cặp đồ thị, xem chúng có là một hay không? Ngày 11 tháng 12 năm 2015, László Babai ở Đại học Chicago đưa lên mạng một bài báo với một phương pháp hứa hẹn nhanh hơn hẳn mọi phương pháp trước đó. Ngày 4 tháng 1 năm 2017 ông viết rằng Harald Helfgott đã tìm thấy một lỗi, và ông rút lại lời khẳng định về tốc độ. Ngày 7 tháng 1 ông tìm ra cách sửa, ngày 9 tháng 1 ông báo rằng lời khẳng định đứng vững trở lại. Dù vậy, chưa ai biết một phương pháp cho mọi đồ thị mà thời gian không vượt quá một lũy thừa cố định của số chấm $n$, chẳng hạn $n^3$. Với $n^3$, số chấm tăng gấp đôi thì thời gian tăng gấp tám. Thời gian mà ông hứa được vẫn tăng nhanh hơn mọi lũy thừa như thế.

*Nguồn: László Babai, "Graph Isomorphism update, January 9, 2017", people.cs.uchicago.edu, và arXiv:1512.03547, cùng đọc ngày 31 tháng 12 năm 2026.*
