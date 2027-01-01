---
title: Mũi tên không có độ dài
form: 2
quote: "Quy tắc thì bốn mươi năm nay vẫn đúng. Dạo này chỉ có mũi tên là kém đi thôi."
by: "Bác thợ làm thước, nói với khách"
---

Ở bàn đo của Xưởng Tối, thứ gì xuống tới nơi cũng được đo trước rồi mới được chào hỏi. Cái bàn dài mười hai mét, mỗi đầu treo một ngọn đèn, và bác thợ làm thước ngồi trong khoảng tối ở giữa. Bác từng làm thước cho đủ mọi thứ trên đời: một cây thước mềm để đo lươn, một cây thước gập được để đo những cuộc cãi nhau. Trên đầu bác treo tấm thẻ đồng ghi quy tắc đo mũi tên. *Lấy mỗi số nhân với chính nó. Cộng lại. Rồi khai căn.*

Dưới này người ta gọi là mũi tên bất cứ thứ gì có thể cộng với nhau và kéo giãn ra được. Sách vở gọi đó là vector. Phần lớn chúng được gửi tới dưới dạng một bộ số. Mũi tên $(3,4)$ cho $9+16=25$, căn bậc hai của $25$ là $5$. Quy tắc ấy đã làm việc suốt bốn mươi năm, đến nỗi chẳng ai còn ngước lên đọc tấm thẻ nữa.

Hôm ấy, thang máy đưa xuống Oliver, cô bé Alice và một chiếc hộp gỗ dẹt. Phiếu gửi ghi: *một mũi tên, gồm hai số $1$ và $i$*. Bác thợ tính, viết lên nắp hộp "độ dài bằng $0$", rồi kéo ngăn tủ dành cho những mũi tên có độ dài $0$. Trong ngăn ấy xưa nay chỉ có mỗi mũi tên $(0,0)$, vốn chẳng chiếm chỗ nào. Chiếc hộp không to, nhưng cũng chiếm chỗ hẳn hoi, và ngăn tủ không sao đóng lại được.

Một vật nằm sờ sờ trên bàn, sao lại có độ dài bằng $0$?

## Những chiếc kim trên mặt số

Chiếc hộp to bằng lát bánh mì. Trên hộp có hai mặt số, mỗi mặt số ứng với một số của mũi tên, và mỗi mặt số chỉ có một chiếc kim. Alice đã gặp loại số này rồi. Ở Xưởng Tối chúng được gọi là những con số biết quay, còn ở trường gọi là **số phức**. Những điều cần nhớ về chúng cũng không nhiều.

Một số thực là chiếc kim nằm trên đường ngang. Với số $1$, kim dài $1$ và chỉ sang phải; với số $-1$, kim chỉ sang trái. Vậy nhân với $-1$ là quay nửa vòng. Số $i$ là chiếc kim dài $1$ chỉ thẳng lên trên, và nhân với $i$ là quay một phần tư vòng, ngược chiều kim đồng hồ. Quay hai lần một phần tư vòng thì được nửa vòng. Đẳng thức $i\cdot i=-1$ chỉ nói có thế.

![Hình 1. Nhân với i là quay kim một phần tư vòng. Sau hai lần quay, số 1 trở thành số âm 1.](figs/01-vi.svg)

Mọi số phức đều viết được là $a+bi$, trong đó $a$ và $b$ là hai số thực: đi sang phải $a$, rồi đi lên $b$. Theo định lý Pythagoras, chiếc kim dài $\sqrt{a^2+b^2}$. Đó là **độ lớn** của số phức, sách giáo khoa gọi là môđun, và với số $z$ người ta viết là $|z|$. Soi chiếc kim qua đường ngang như soi gương thì $a+bi$ thành $a-bi$. Ảnh trong gương ấy là **số phức liên hợp** của $z$, ký hiệu là $\bar z$.

| Số $z$ | Chiếc kim | Số liên hợp $\bar z$ | Độ lớn $\lvert z\rvert$ |
|---|---|---|---|
| $3$ | sang phải, dài $3$ | $3$ | $3$ |
| $i$ | lên trên, dài $1$ | $-i$ | $1$ |
| $2+i$ | sang phải $2$, lên $1$ | $2-i$ | $\sqrt5$ |
| $1-i$ | sang phải $1$, xuống $1$ | $1+i$ | $\sqrt2$ |

Một số đem nhân với ảnh trong gương của chính nó thì được gì? Với $2+i$, ta có $(2-i)(2+i)=4+2i-2i-i^2=5$. Nói chung,

$$\bar z\,z=(a-bi)(a+bi)=a^2+b^2=|z|^2.$$

Hai tích ở giữa triệt tiêu nhau, còn lại một số thực không bao giờ âm. Nhìn hình cũng thấy. Nhân với một số phức bất kỳ là quay kim đi một góc bằng góc của số ấy, như $i$ quay kim một phần tư vòng. (Ta dùng lại quy tắc này ở trường; lý do nằm trong công thức sin và cos của một tổng.) Ảnh trong gương thì quay kim ngược lại đúng góc đó, nên kim trở về đường ngang và chỉ sang phải.

![Hình 2. Số 2 + i, độ lớn của nó và ảnh của nó trong gương.](figs/02-vi.svg)

## Độ dài đi đâu mất?

Bây giờ mới đến lúc đọc kỹ tấm thẻ treo trên bàn. Trong hộp, số thứ nhất cho $1\cdot1=1$, một chiếc kim chỉ sang phải. Số còn lại cho $i\cdot i=-1$, một chiếc kim chỉ sang trái. Chiếc này nuốt mất chiếc kia, và tổng bằng $0$.

![Hình 3. Quy tắc cũ với mũi tên (1, i). Bình phương của số còn lại chỉ sang trái và lấy đi mất bình phương của số đầu.](figs/03-vi.svg)

Oliver ngờ rằng chẳng qua hôm nay xui, bèn thử với mũi tên $(1,2i)$. Quy tắc cho $1-4=-3$. "Cái này còn ngắn hơn cả số 0," cậu nói, "vậy phải đóng thêm một ngăn tủ ở dưới ngăn dưới cùng."

Mũi tên chẳng có lỗi gì. Quy tắc kia được đặt ra cho số thực, mà bình phương của số thực thì không bao giờ âm. Trong bộ số có chữ $i$ thì điều đó không còn đúng nữa. Trong khi ấy, độ dài phải là một số thực, và phải lớn hơn $0$ với mọi mũi tên khác vector $0$.

Alice lấy tay che một mặt số và nhìn vào mặt số còn lại. Một mặt số với số $z$ cũng là một mũi tên, và độ dài của mũi tên ấy chỉ có thể là độ dài của chiếc kim. Bình phương độ dài này là $\bar zz$ chứ không phải $zz$. Nghĩa là trước khi nhân, thước phải soi gương một trong hai thừa số.

$$\begin{aligned}(1,i):&\quad \bar1\cdot1+\bar i\cdot i=1+(-i)\,i=1+1=2\\(1,2i):&\quad 1+(-2i)(2i)=1+4=5\end{aligned}$$

Mũi tên đầu dài $\sqrt2$, khoảng $1{,}41$, mũi tên sau dài $\sqrt5$. Với $(3,4)$ thì mọi thứ vẫn như cũ, vì chiếc kim nằm trên đường ngang soi gương vẫn là chính nó. Bác thợ lấy chiếc hộp ra, và ngăn tủ tự khép lại.

![Hình 4. Quy tắc mới với cùng mũi tên ấy. Một thừa số được soi gương trước khi nhân, và cả hai tích đều chỉ sang phải.](figs/04-vi.svg)

::: {.verse}
**Chiếc hộp trên bàn**

| Hộp nằm chiếm chỗ trên bàn,
| Thước già cộng mãi vẫn hoàn số không.
| Soi gương một chiếc, nhân xong,
| Hai kim một hướng, cộng chung được hai.
|
| Ngăn kia khép lại then cài,
| Ai còn có chút độ dài xin ra.
| Chủ ngăn chẳng có gì mà
| Vẫn nằm một góc, cửa nhà thênh thang.
:::

## Ai đứng bên trái?

Cây thước loại này không chỉ đo từng mũi tên. Quy tắc cũ còn nhận được hai mũi tên một lúc: nhân từng cặp số, cộng lại, và kết quả bằng $0$ nghĩa là hai mũi tên vuông góc. Quy tắc mới cũng làm được như thế, có điều phải quyết định soi gương mũi tên nào. Ở bàn đo này, đó là mũi tên bên trái. Với hai mũi tên $u$ và $v$, mỗi mũi tên có hai số, thước chỉ

$$\langle u,v\rangle=\bar u_1v_1+\bar u_2v_2.$$

Lấy $u=(1+i,\ 1+2i)$ và $v=(3,\ 1-i)$, rồi cho hai mũi tên đổi chỗ.

| Thứ tự | Cặp số đầu | Cặp số sau | Thước chỉ |
|---|---|---|---|
| $\langle u,v\rangle$ | $(1-i)\cdot3=3-3i$ | $(1-2i)(1-i)=-1-3i$ | $2-6i$ |
| $\langle v,u\rangle$ | $3\,(1+i)=3+3i$ | $(1+i)(1+2i)=-1+3i$ | $2+6i$ |

Từ nay thứ tự có ý nghĩa, nhưng hai kết quả là ảnh của nhau trong gương. Khi đổi chỗ, thừa số đang được soi gương trở lại như cũ, còn thừa số kia thì được soi. Vậy cả hai thừa số đều đổi thành ảnh của mình. Khi ấy tích cũng đổi thành ảnh của nó, vì chỉ những số hạng có một chữ $i$ mới đổi dấu:

$$\begin{aligned}(a+bi)(c+di)&=(ac-bd)+(ad+bc)\,i,\\(a-bi)(c-di)&=(ac-bd)-(ad+bc)\,i.\end{aligned}$$

Cộng các ảnh lại thì được ảnh của tổng, nên hai số chỉ của thước là một cặp liên hợp. Còn một mũi tên đo với chính nó thì đổi chỗ bao nhiêu lần cũng vậy. Kết quả trùng với ảnh của chính nó, nên đó là một số thực.

![Hình 5. Hai kết quả của thước. Hai mũi tên đổi chỗ thì chiếc kim kết quả được soi gương qua đường ngang.](figs/05-vi.svg)

Từ đó còn suy ra một điều nữa. Nhân mũi tên bên phải với $i$ thì kết quả cũng được nhân với $i$: $\langle u,iv\rangle=i(2-6i)=6+2i$. Nhân mũi tên bên trái với $i$ thì thừa số ấy đi ra ngoài qua chiếc gương: $\langle iu,v\rangle=-i(2-6i)=-6-2i$. Nhiều cuốn sách lại soi gương mũi tên bên phải. Trước khi dùng một hệ thức chép từ sách khác, bạn hãy xem sách ấy soi gương bên nào.

## Thế nào thì được gọi là thước?

Đã đến lúc cây thước có tên đàng hoàng, đặt theo tên nhà toán học Charles Hermite. Trên một không gian vector với các hệ số phức, **tích vô hướng Hermite** là quy tắc cho ứng mỗi cặp vector $u,v$ với một số phức $\langle u,v\rangle$ và có ba tính chất sau.

1. Tuyến tính ở bên phải: $\langle u,v+w\rangle=\langle u,v\rangle+\langle u,w\rangle$ và $\langle u,cv\rangle=c\,\langle u,v\rangle$ với mọi số phức $c$.
2. Đổi chỗ thì được số liên hợp: $\langle v,u\rangle=\overline{\langle u,v\rangle}$.
3. Mũi tên nào cũng có độ dài: $\langle u,u\rangle$ là số thực lớn hơn $0$ với mọi $u$ khác vector $0$.

Độ dài, hay **chuẩn**, của $u$ là $\lVert u\rVert=\sqrt{\langle u,u\rangle}$. Gộp hai tính chất đầu lại thì biết chuyện gì xảy ra ở bên trái: hệ số $c$ đi ra ngoài thành $\bar c$. Người ta gọi như vậy là tuyến tính liên hợp.

Không chỉ một cây thước có đủ ba tính chất ấy. Có thể cho mặt số thứ nhất trọng số $3$, mặt số thứ hai trọng số $5$, và thước chỉ $3\bar u_1v_1+5\bar u_2v_2$. Nếu hai trọng số là $1$ và $-1$ thì mũi tên $(0,1)$ có bình phương độ dài bằng $-1$, còn nếu là $1$ và $i$ thì bằng $i$. Vì thế các trọng số phải là số thực dương. Hàm số liên tục cũng đo được: lấy liên hợp các giá trị của hàm thứ nhất, nhân với giá trị của hàm thứ hai, rồi tính trung bình. Trên đoạn từ $0$ đến $1$, thước chỉ $\frac12$ giữa hai hàm $1$ và $x$, vì trung bình của $1\cdot x$ là $\frac12$.

## Một góc vuông chỉ có trên giấy

Oliver chưa chịu. Mỗi mặt số cần hai số thực, vậy chiếc hộp $(1,i)$ có thể viết thành bộ bốn số thực $(1,0,0,1)$, mà với số thực thì quy tắc cũ có sai bao giờ đâu. Cậu nói đúng, và riêng về độ dài thì hai cách cho cùng một kết quả: $1+1=2$. Nhưng hãy xem hai mũi tên. Quay cả hai chiếc kim trong hộp một phần tư vòng, $u=(1,i)$ trở thành $iu=(i,-1)$, viết bằng số thực là $(0,1,-1,0)$. Quy tắc cũ cho $0+0+0+0=0$, tức là vuông góc. Cây thước mới lại chỉ $\langle u,iu\rangle=i\cdot2=2i$, khác $0$.

![Hình 6. Mũi tên (1, i) và chính mũi tên ấy nhân với i. Viết bằng bốn số thực thì chúng vuông góc, còn theo thước mới thì không.](figs/06-vi.svg)

Thước mới phản đối là phải. Mũi tên sau chỉ là một bội của mũi tên trước, mà hai mũi tên nằm trên cùng một đường thẳng thì không nên coi là vuông góc với nhau. Phần thực của kết quả chính là số mà quy tắc cũ tính ra từ bốn số thực, vì phần thực của $(a-bi)(c+di)$ là $ac+bd$. Phần ảo, tức là số đứng trước $i$, thì quy tắc cũ bỏ mất. Ở đây số ấy là $2$. Thước mới chỉ nói hai mũi tên vuông góc khi cả hai phần đều bằng $0$.

Chiếc gương còn cho ta một cách viết dùng hằng ngày. Nếu $u$ và $v$ viết thành cột thì $\langle u,v\rangle$ là một hàng nhân với một cột: đặt $u$ nằm ngang thành hàng rồi lấy liên hợp từng số. Hàng ấy ký hiệu là $u^*$, và $\langle u,v\rangle=u^*v$. Cả một tấm biển, tên gọi của ma trận ở Xưởng Tối, cũng làm được như thế. Lật nó qua đường chéo chính để hàng thành cột, rồi lấy liên hợp từng số. Kết quả là **ma trận chuyển vị liên hợp** $A^*$.

$$A=\begin{pmatrix}1&i\\2-i&3\end{pmatrix}\qquad A^*=\begin{pmatrix}1&2+i\\-i&3\end{pmatrix}$$

![Hình 7. Một tấm biển và ma trận chuyển vị liên hợp của nó: lật qua đường chéo chính, rồi soi gương từng chiếc kim.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ chiếc hộp trong ngăn tủ đến cây thước có hai bên.](figs/08-vi.svg)

Bàn đo đã có lại quy tắc của mình, và tấm thẻ đồng chỉ phải khắc thêm vài chữ. *Lấy ảnh trong gương của mỗi số nhân với số ấy. Cộng lại. Rồi khai căn.* Rồi bác thợ sơn lên mỗi đầu bàn một chữ: *trái* và *phải*.

::: {.verse}
**Bên trái, bên phải**

| Hôm nay tớ bên trái,
| Kim chúc xuống tối đen.
| Cậu sang thay chỗ tớ,
| Kim chỉ lên ngọn đèn.
|
| Tớ đo mình với tớ,
| Đổi chỗ cũng bằng thừa.
| Kim chẳng lên, chẳng xuống,
| Cứ nằm ngang như xưa.
:::

Tối hôm ấy thang máy đưa xuống thêm hai chiếc hộp, $(1,i,0)$ và $(0,1,1)$. Một vị khách đặt mua một cặp mũi tên vuông góc, mà cây thước lại chỉ $-i$ giữa hai mũi tên này. Bác thợ cúi xuống gầm bàn, lấy lên một cái bào. Bào một mũi tên cho đến khi nó vuông góc với mũi tên kia, liệu có được không?

## Bí mật toán học

> **Tích vô hướng Hermite.** Cho $V$ là một không gian vector trên trường số phức. Một tích vô hướng Hermite cho ứng mỗi cặp $u,v$ trong $V$ với một số phức $\langle u,v\rangle$ sao cho
>
> 1. $\langle u,v+w\rangle=\langle u,v\rangle+\langle u,w\rangle$ và $\langle u,cv\rangle=c\,\langle u,v\rangle$,
> 2. $\langle v,u\rangle=\overline{\langle u,v\rangle}$,
> 3. $\langle u,u\rangle>0$ với mọi $u\ne0$.
>
> Từ 1 và 2 suy ra $\langle cu,v\rangle=\bar c\,\langle u,v\rangle$.
>
> **Cây thước thông thường.** Với các bộ $n$ số phức, $\langle u,v\rangle=\bar u_1v_1+\dots+\bar u_nv_n=u^*v$, và $\lVert u\rVert^2=|u_1|^2+\dots+|u_n|^2$.
>
> **Ma trận chuyển vị liên hợp.** $A^*$ là ma trận mà số ở hàng $j$, cột $k$ là số liên hợp của số ở hàng $k$, cột $j$ của $A$.

Cặp ngoặc nhọn $\langle\ ,\ \rangle$ giữ hai mũi tên, trong đó mũi tên bên trái được lấy liên hợp. Vạch ngang trên đầu một số là ảnh của số ấy khi soi gương qua đường ngang. Hai vạch đôi $\lVert u\rVert$ là độ dài của một mũi tên, còn hai vạch đơn $|z|$ là độ lớn của một số. Thiếu tính chất 3 thì chữ "độ dài" mất nghĩa, và quy tắc cũ hỏng đúng ở chỗ này.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số phức | Một chiếc kim trên một mặt số | Những con số biết quay |
| Số liên hợp $\bar z$ | Chiếc kim trong gương | Gỡ bỏ phần quay: $\bar zz=\lvert z\rvert^2$ |
| Tích vô hướng Hermite | Cây thước soi gương mũi tên bên trái | Đo độ dài và nhận ra góc vuông khi có số phức |
| Đối xứng liên hợp | Đổi chỗ thì kết quả soi gương | $\langle u,u\rangle$ là số thực |
| Chuẩn | Chiếc hộp không vừa ngăn tủ | Chỉ vector $0$ mới có độ dài $0$ |
| Chuyển vị liên hợp $A^*$ | Lật tấm biển, soi gương từng chiếc kim | Viết tích vô hướng thành hàng nhân cột |

## Thử nghĩ xem

1. Mũi tên $(2,\ 1-i)$ dài bao nhiêu? Quy tắc cũ cho kết quả gì?
2. Trong ba mũi tên $(i,1)$, $(1,i)$ và $(1,-i)$, những mũi tên nào vuông góc với $(1,i)$?
3. Có người làm một cây thước với hai trọng số $1$ và $0$, tức là $\langle u,v\rangle=\bar u_1v_1$. Tính chất nào trong ba tính chất bị hỏng?

::: {.answers}
**Lời giải.** 1. $\lVert u\rVert^2=4+(1+i)(1-i)=4+2=6$, vậy độ dài là $\sqrt6$. Quy tắc cũ cho $4+(1-i)^2=4-2i$, thậm chí không phải là số thực. 2. Với $(i,1)$, thước chỉ $1\cdot i+(-i)\cdot1=0$, tức là vuông góc. Với $(1,i)$, thước chỉ $2$. Với $(1,-i)$, thước chỉ $1+(-i)(-i)=1-1=0$, cũng vuông góc. Hai mũi tên $(i,1)$ và $(1,-i)$ nằm trên cùng một đường thẳng, vì $i\cdot(1,-i)=(i,1)$. 3. Tính chất thứ ba. Mũi tên $(0,1)$ có độ dài $0$ mặc dù khác vector $0$.
:::

## Ghi chú lịch sử

**Người đo đạc.** Người đầu tiên vẽ số phức thành những hướng trên mặt phẳng không phải là một giáo sư. Caspar Wessel làm nghề đo đạc bản đồ cho Viện Hàn lâm Khoa học Hoàng gia Đan Mạch, và cách vẽ ấy đã có trong một bản báo cáo đo đạc ông viết năm 1787. Bài viết của ông về chuyện này được đọc trước Viện Hàn lâm ngày 10 tháng 3 năm 1797 và in năm 1799. Argand tìm ra lại ý tưởng này năm 1806, Gauss năm 1831. Những chiếc kim dài ngắn, xoay về đủ hướng trên chiếc hộp gỗ chính là hình vẽ của Wessel.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Caspar Wessel", MacTutor History of Mathematics Archive.*

**Tên của ảnh trong gương.** Năm 1821, trong giáo trình giải tích của mình, Augustin-Louis Cauchy cần một cái tên chung cho hai số $a+bi$ và $a-bi$. Ông gọi chúng là *conjuguées*, tức là liên hợp. Còn chính những số $a+bi$ thì được Gauss đặt tên là số phức, vì trước đó cả $bi$ lẫn $a+bi$ đều bị gọi chung là số ảo. Ngày nay, mỗi số trong cặp của Cauchy vẫn được gọi là số liên hợp của số kia.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*
