---
title: Những điều luật của một thế giới
form: 2
quote: "Cả đời tôi chẳng làm ai thay đổi được chút gì. Thế mà người ta phong chức cho tôi vì đúng chuyện ấy."
by: "Miếng kính cửa sổ, ngày nhậm chức vector-không"
---

Trong thư viện của giáo sư Abel có một chiếc đồng hồ, cứ đúng giờ lại cất tiếng chim. Chưa ai bảo cho đồng hồ biết mình là chim gì, nên mỗi giờ nó thử một giọng, và mười giờ sáng chủ nhật hôm ấy nó làm chim cú. Dưới đồng hồ kê một chiếc bàn dài. Giáo sư đã bày sẵn lên bàn năm món: một tấm bản đồ có vẽ mũi tên, một cuốn sổ ghi nhiệt độ, một trang đại số, một hộp màu vẽ và một bản nhạc. Trên cùng ông đặt chiếc kính lúp, để giấy khỏi cuộn lại.

"Trong mấy món này, món nào là vector?" ông hỏi.

Oliver chẳng cần nghĩ lâu. Suốt mùa hè, cậu biết vector là một mũi tên, hoặc là hai, ba con số để tả mũi tên ấy. Bản đồ thì đầy mũi tên. Mấy món kia không món nào có đầu nhọn. Cậu kéo tấm bản đồ về phía mình, rồi lịch sự đẩy những thứ còn lại ra xa.

Cô bé Alice chưa đẩy món nào. Mũi tên là một loại vector, điều đó cô biết. Cô muốn biết chữ "vector" nghĩa là gì khi trước mặt không có mũi tên nào. Một vật phải làm được những gì thì mới được gọi là vector?

![Hình 1. Năm món trên bàn và chiếc kính lúp. Lúc đầu, Oliver chỉ chắc chắn về một món.](figs/01-vi.svg)

## Hai việc ta vẫn làm với mũi tên

Thử nhớ lại xem có mũi tên trong tay thì ta làm gì. Chỉ có hai việc. Việc thứ nhất là **cộng**: đặt gốc mũi tên sau vào ngọn mũi tên trước, rồi nối từ điểm đầu đến điểm cuối. Việc thứ hai là **nhân với một số**: nhân với hai thì mũi tên dài gấp đôi, nhân với một nửa thì ngắn đi một nửa, nhân với trừ một thì nó quay ngược lại.

Bây giờ mở cuốn sổ ra. Tối nào giáo sư cũng ghi xem buổi sáng, buổi trưa và buổi tối hôm ấy ấm hơn hay lạnh hơn hôm trước mấy độ.

| Mức thay đổi | Sáng | Trưa | Tối |
|---|---:|---:|---:|
| Từ thứ hai sang thứ ba | +2 | −1 | 0 |
| Từ thứ ba sang thứ tư | +1 | +3 | −2 |
| Từ thứ hai sang thứ tư | +3 | +2 | −2 |

Hàng thứ ba là tổng của hai hàng trên. Chẳng thấy mũi tên đâu, vậy mà cộng vẫn có nghĩa: thay đổi lần này rồi đến lần kia. Nhân cũng có nghĩa. Viết hàng thứ nhất thành một bộ số, $(+2;-1;0)$. Nhân nó với ba thì được $(+6;-3;0)$. Nhân nó với trừ một thì được $(-2;+1;0)$, mức thay đổi đưa mọi thứ về như cũ.

![Hình 2. Phép cộng và phép nhân với một số. Bên trái làm với mũi tên, bên phải làm với mức thay đổi nhiệt độ.](figs/02-vi.svg)

Vậy điều giáo sư muốn hỏi là một vật phải cư xử thế nào thì mới là vector. Ông lấy một tờ giấy mới, viết lên đầu trang mấy chữ: *Hiến pháp của một thế giới*.

## Mười điều luật

Lấy một tập hợp $V$ gồm những vật bất kỳ. Giả sử ta có cách cộng hai vật trong $V$, và có cách nhân một vật với một số thực, tức là một số bất kỳ trên trục số. Nếu mười điều luật dưới đây đều đúng thì $V$ được gọi là một **không gian vector**, và mỗi vật trong đó được gọi là một **vector**. Chữ "vector" chỉ có nghĩa ấy thôi. Một vật là vector vì nó sống trong một thế giới như thế.

Trong bảng, $\mathbf u$, $\mathbf v$, $\mathbf w$ là những vector bất kỳ của $V$, còn $a$, $b$ là những số bất kỳ. Chữ $\mathbf 0$ in đậm là một vector của $V$, gọi là vector-không, chứ không phải số $0$.

| Điều | Nói bằng lời | Viết bằng ký hiệu |
|---:|---|---|
| 1 | Tổng của hai thành viên vẫn là thành viên | $\mathbf u+\mathbf v$ thuộc $V$ |
| 2 | Ai đứng trước cũng được | $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ |
| 3 | Hai người nào cộng trước cũng được | $(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$ |
| 4 | Có một vector $\mathbf 0$, cộng vào ai cũng để người ấy y nguyên | $\mathbf v+\mathbf 0=\mathbf v$ |
| 5 | Ai cũng có một vector đối | $\mathbf v+(-\mathbf v)=\mathbf 0$ |
| 6 | Bội của một thành viên vẫn là thành viên | $a\mathbf v$ thuộc $V$ |
| 7 | Nhân hai lần có thể gộp làm một | $a(b\mathbf v)=(ab)\mathbf v$ |
| 8 | Nhân với 1 thì ai vẫn là người ấy | $1\mathbf v=\mathbf v$ |
| 9 | Cộng rồi nhân, hay nhân từng người rồi cộng, đều như nhau | $a(\mathbf u+\mathbf v)=a\mathbf u+a\mathbf v$ |
| 10 | Cộng hai số rồi nhân, hay nhân với từng số rồi cộng, đều như nhau | $(a+b)\mathbf v=a\mathbf v+b\mathbf v$ |

Đọc lại lần nữa và để ý xem bảng này thiếu gì. Không thấy nói gì đến chiều dài, đến hướng, hay đến đầu nhọn.

![Hình 3. Ba điều luật vẽ bằng mũi tên. Trong mỗi hình, đi hai cách khác nhau vẫn đến cùng một chỗ.](figs/03-vi.svg)

Những mức thay đổi nhiệt độ giữ đúng cả mười điều. Lý do là mỗi mức thay đổi gồm ba con số thường, mà với số thường thì điều nào cũng đã đúng sẵn. Trong cuốn sổ, ta chỉ dùng mỗi điều ba lần: cho buổi sáng, cho buổi trưa và cho buổi tối. Vector $\mathbf 0$ của thế giới này là cái ngày chẳng có gì thay đổi, $(0;0;0)$.

## Những thế giới không đạt

Muốn hiểu một điều luật thì hãy nhìn vào chỗ nó bị phạm. Lấy một tầng kệ cao hơn sàn nhà đúng một bậc, và xét tất cả những mũi tên xuất phát từ góc sàn rồi kết thúc trên tầng ấy. Mũi tên $(2;1)$ đi sang phải hai bước, lên một bậc. Mũi tên $(1;1)$ đi sang phải một bước, lên một bậc. Cả hai đều kết thúc trên tầng thứ nhất. Tổng của chúng là $(3;2)$, tức là đã lên tầng thứ hai. Vậy điều 1 bị phạm. Điều 6 cũng thế, vì hai lần $(1;1)$ là $(2;2)$. Vector-không thì vẫn nằm ở góc sàn, có lên kệ đâu, nên điều 4 bị phạm. Kéo theo đó là điều 5, vì vector đối của $(1;1)$ chỉ xuống dưới sàn.

Bây giờ lấy riêng những mũi tên có tọa độ nguyên, như $(1;0)$ hay $(4;-7)$. Cộng hai mũi tên như thế vẫn ra một mũi tên có tọa độ nguyên, và $\mathbf 0=(0;0)$ cũng có tọa độ nguyên. Nhưng một nửa của $(1;0)$ là $(\tfrac12;0)$, tọa độ không còn nguyên nữa. Chín điều đúng, riêng điều 6 bị phạm.

![Hình 4. Bên trái: hai mũi tên kết thúc trên tầng thứ nhất, tổng của chúng lên tầng thứ hai. Bên phải: một nửa của một mũi tên nguyên rơi vào giữa các điểm.](figs/04-vi.svg)

Điều 1 và điều 6 nói rằng cộng thế nào, nhân thế nào cũng không ra khỏi thế giới. Khi hai điều ấy đúng, ta nói thế giới **đóng** với phép cộng và phép nhân với số. Thế giới có thể đông hay vắng, miễn là làm tính với các thành viên thì kết quả vẫn ở trong.

## Oliver tiết kiệm mực

Oliver thấy mười điều là hơi nhiều. Cậu nghi có vài điều được thêm vào chỉ để cho tròn chục, nhất là điều 8. Một nhân với cái gì mà chẳng ra chính cái ấy, việc gì phải lập hẳn một điều luật? Cậu gạch điều 8 đi. Nhân tiện đang cầm bút, cậu nghĩ ra luôn một cách nhân đỡ tốn mực. Muốn nhân một cặp số, Oliver chỉ nhân số thứ nhất, còn chỗ số thứ hai thì viết $0$:

$$5\cdot(3;2)=(15;0)$$

Phép cộng vẫn để như cũ. Alice dò từ trên xuống để bắt lỗi. Nhân với $5$ rồi nhân với $2$, được $(30;0)$. Nhân thẳng với $10$, cũng được $(30;0)$. Điều 7 không có ý kiến gì. Điều 9 và điều 10 cũng không, vì chúng đúng với số thứ nhất, còn ở chỗ số thứ hai thì vế nào cũng là $0$.

Thế rồi đến $1\cdot(3;2)=(3;0)$. Nhân với $1$ là xin để yên, vậy mà mất một nửa.

![Hình 5. Cách nhân của Oliver qua được chín điều. Chỉ điều 8 nhận ra có một con số đã mất.](figs/05-vi.svg)

Điều 8 sinh ra là vì vậy. Nhờ điều ấy, nhân xong vẫn còn nguyên vector ban đầu để mà nhận ra. Bỏ điều 8 đi, phép nhân có thể đánh rơi một phần của mọi vector mà chín điều kia không hề hay biết. Alice viết xuống cuối tờ giấy của Oliver:

::: {.verse}
**Điều luật ngủ gật**

| Điều Tám hay ngủ gật,
| Cả ngày chẳng nói chi.
| "Nhân với một," ông bảo,
| "Thì chẳng đổi thay gì."
|
| Oliver gạch bỏ,
| Rồi nhân kiểu của mình.
| Ba, hai đem nhân một,
| Hai biến mất thình lình.
|
| Chín điều kia gật gù:
| "Phép này không sai đâu."
| Chỉ mình ông ngủ gật
| Đứng dậy và lắc đầu.
:::

## Ngăn kéo đựng kính lúp

Mắt giáo sư không còn tinh như xưa, nên ông có cả một ngăn kéo đựng kính lúp. Có chiếc phóng to $2$ lần, có chiếc phóng to $3$ lần, và cỡ nào khác cũng có. Những chiếc có độ phóng to nhỏ hơn $1$ thì làm mọi thứ nhỏ đi. Trong truyện này, nhìn qua hai chiếc kính chồng lên nhau thì độ phóng to của chúng nhân với nhau. Kính $2$ chồng lên kính $3$ thì mọi thứ to gấp $6$.

Alice tự hỏi những chiếc kính có họp thành một thế giới không. "Cộng" hai chiếc kính là dùng chúng cùng một lúc. Cô khoanh một vòng tròn quanh dấu cộng để khỏi ai nhầm với dấu cộng thường: $2\oplus3=6$. "Nhân một chiếc kính với $3$" là dùng nó ba lần, được độ phóng to $2\cdot2\cdot2=2^3=8$. Các vector của thế giới này là tất cả các số dương.

Thế một nửa lần kính $2$ là kính nào? Hai cái "một nửa" ấy chồng lên nhau phải cho lại kính $2$. Vậy đó là chiếc kính có độ phóng to nhân với chính nó thì bằng $2$, tức là $\sqrt2$, khoảng $1{,}41$. Còn trừ một lần kính $2$ phải xóa được tác dụng của kính $2$, nên đó là kính $\tfrac12$. Ở trường, hai số ấy được viết thành lũy thừa: $2^{1/2}=\sqrt2$ và $2^{-1}=\tfrac12$. Trong thế giới này, $a$ lần kính $x$ luôn là kính $x^a$.

Còn vector-không là kính nào? Trong ngăn kéo chẳng có kính nào ghi số $0$. Nhưng điều 4 có đòi số $0$ đâu. Điều ấy chỉ đòi một vector cộng vào ai cũng để người ấy y nguyên, và đó là chiếc kính có độ phóng to $1$: một miếng kính cửa sổ. Vector đối của kính $2$ là kính $\tfrac12$, vì $2\cdot\tfrac12=1$.

| | Mức thay đổi nhiệt độ | Kính lúp |
|---|---|---|
| Phép cộng | $(2;-1;0)+(1;3;-2)=(3;2;-2)$ | $2\oplus3=2\cdot3=6$ |
| Vector $\mathbf 0$ | $(0;0;0)$ | $1$ |
| Vector đối | của $(2;-1;0)$ là $(-2;1;0)$ | của $2$ là $\tfrac12$ |
| Nhân với ba | $(2;-1;0)$ thành $(6;-3;0)$ | $2$ thành $2^3=8$ |
| Điều 7 nói | $a(b\mathbf v)=(ab)\mathbf v$ | $(x^b)^a=x^{ab}$ |
| Điều 10 nói | $(a+b)\mathbf v=a\mathbf v+b\mathbf v$ | $x^{a+b}=x^a\cdot x^b$ |

Cả mười điều đều đúng. Trong thế giới kính lúp, chúng chính là các quy tắc lũy thừa ta học ở trường. Vậy "vector-không" là tên một chức vụ. Ở mỗi thế giới, ai cộng vào mà không làm người khác đổi thì người ấy giữ chức.

![Hình 6. Thế giới của những chiếc kính. Bước một bước sang phải thì mọi thứ to gấp đôi, và vector-không của thế giới này đứng ở số 1.](figs/06-vi.svg)

## Những điều được tặng thêm

Có thế giới nào có đến hai vector-không chăng? Giả sử hai chiếc kính $\mathbf 0$ và $\mathbf 0'$ cùng nhận chức ấy. Hãy chồng chúng lên nhau. Vì $\mathbf 0'$ không làm ai đổi khác nên kết quả là $\mathbf 0$. Vì $\mathbf 0$ cũng không làm ai đổi khác nên kết quả là $\mathbf 0'$. Kết quả chỉ có một, nên hai chiếc kính ấy là một.

![Hình 7. Hai vector cùng nhận mình là vector-không. Tổng của chúng phải bằng cả hai, nên chúng chỉ là một.](figs/07-vi.svg)

Trong lập luận trên không có gì riêng của kính. Ta chỉ dùng điều 2 và điều 4, nên nó đúng ở mọi thế giới giữ đủ mười điều. Có những điều khác cũng suy ra được như thế.

- **Số $0$ nhân với ai cũng ra vector $\mathbf 0$.** Theo điều 10, $0\mathbf v=(0+0)\mathbf v=0\mathbf v+0\mathbf v$. Bây giờ cộng vào cả hai vế vector đối của $0\mathbf v$. Điều 5 nói rằng có vector ấy, điều 3 và điều 4 giúp thu gọn phần còn lại, và ta được $\mathbf 0=0\mathbf v$. Điều 9 cũng cho $a\mathbf 0=\mathbf 0$ theo cách ấy, từ $a\mathbf 0=a(\mathbf 0+\mathbf 0)=a\mathbf 0+a\mathbf 0$.
- **Trừ một nhân với một vector ra vector đối của nó.** Theo điều 8 và điều 10, $\mathbf v+(-1)\mathbf v=(1+(-1))\mathbf v=0\mathbf v=\mathbf 0$.
- **Không ai có hai vector đối.** Giả sử $\mathbf w$ và $\mathbf w'$ cùng là vector đối của $\mathbf v$. Hãy tính $\mathbf w+\mathbf v+\mathbf w'$. Cộng hai vector bên trái trước thì được $\mathbf w'$. Cộng hai vector bên phải trước thì được $\mathbf w$. Vậy hai vector ấy là một.

Bõ công đặt luật là ở chỗ này. Chứng minh một lần, chỉ dựa vào mười điều luật, thì kết quả đúng cho mũi tên, cho nhiệt độ, cho kính lúp, và cho cả những thế giới chưa ai nghĩ ra. Các phương pháp ở phần còn lại của cuốn sách đều thuộc loại ấy.

Giờ thì dọn bàn được rồi. Mũi tên trên bản đồ là vector, mức thay đổi trong cuốn sổ cũng là vector. Trang đại số cũng đạt, vì $1+2x$ và $3-x$ cộng lại được $4+x$, nhân lên cũng được. Còn từng điều luật thì để truyện 4.2. Cả chiếc kính lúp cũng đạt, dù nó chỉ được gọi đến để chặn giấy. Riêng hộp màu vẽ thì không. Đỏ trộn với xanh ra tím, nhưng không có màu nào trộn thêm vào tím mà trả lại được chiếc đĩa sạch. Màu vẽ không có vector đối, điều 5 bị phạm.

## Con đường đã đi

![Hình 8. Từ năm món trên bàn đến những điều luật đúng cho tất cả.](figs/08-vi.svg)

Giáo sư treo bản hiến pháp lên cửa thư viện. Bên dưới, Alice ghim thêm một tờ thông báo cho những vị khách ngại đọc danh sách dài:

::: {.verse}
**Thông báo ngoài cửa**

| Không cần đầu nhọn, đuôi dài,
| Cao hay là thấp chẳng ai hỏi gì.
| Cộng, nhân cho đến mấy khi
| Vẫn người trong nước, chẳng đi nước ngoài.
| Cộng vào mà chẳng đổi ai,
| Là ông Không đó, ngồi ngai giữa tòa.
| Bước nào đi được ra xa
| Cũng mang bước đối đưa ta về nhà.
| Đem nhân với một, vẫn là
| Chính ta khi trước, chẳng già chẳng non.
| Năm điều còn lại cỏn con.
| Mời vào ngồi đã, trà ngon đây rồi.
:::

Trên bàn chỉ còn lại bản nhạc. Chiếc đồng hồ vừa thử làm chim họa mi, và kết quả không được hay cho lắm. Giá mà có thể cộng thêm vào một bài hát chút gì, hoặc bớt đi chút gì. Nhưng cộng một bài hát với một bài hát khác thì cộng thế nào?

## Bí mật toán học

> **Định nghĩa.** Một **không gian vector thực** là một tập hợp $V$ có tổng $\mathbf u+\mathbf v\in V$ với mọi $\mathbf u,\mathbf v\in V$ và có tích $a\mathbf v\in V$ với mọi $a\in\mathbb R$, $\mathbf v\in V$, sao cho với mọi $\mathbf u,\mathbf v,\mathbf w\in V$ và mọi $a,b\in\mathbb R$:
>
> $\mathbf u+\mathbf v=\mathbf v+\mathbf u$, $\quad(\mathbf u+\mathbf v)+\mathbf w=\mathbf u+(\mathbf v+\mathbf w)$, $\quad a(b\mathbf v)=(ab)\mathbf v$, $\quad1\mathbf v=\mathbf v$, $\quad a(\mathbf u+\mathbf v)=a\mathbf u+a\mathbf v$, $\quad(a+b)\mathbf v=a\mathbf v+b\mathbf v$,
>
> có một vector $\mathbf 0\in V$ với $\mathbf v+\mathbf 0=\mathbf v$ cho mọi $\mathbf v\in V$, và với mỗi $\mathbf v\in V$ có một vector $-\mathbf v\in V$ với $\mathbf v+(-\mathbf v)=\mathbf 0$.
>
> **Định lý.** Trong mọi không gian vector, chỉ có duy nhất một vector $\mathbf 0$, mỗi vector có đúng một vector đối, $0\mathbf v=\mathbf 0$, $a\mathbf 0=\mathbf 0$ và $(-1)\mathbf v=-\mathbf v$.

Cách đọc ký hiệu: $\mathbb R$ là tập hợp tất cả các số thực, còn $\in$ đọc là "thuộc", nên $\mathbf v\in V$ nghĩa là $\mathbf v$ sống trong $V$. Nhiều giáo trình chỉ đếm tám điều, còn điều 1 và điều 6 thì đưa vào câu mở đầu, như ở đây. Luật vẫn là những luật ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian vector | Bản hiến pháp treo trên cửa thư viện | Nói được vector là gì mà không cần vẽ |
| Điều 1 và điều 6 | Hai mũi tên lên tầng một, tổng lên tầng hai | Biết chắc kết quả không ra khỏi thế giới |
| Điều 8 | $(3;2)$ đi vào, $(3;2)$ đi ra | Chặn những phép nhân đánh rơi mất số |
| Vector $\mathbf 0$ | Miếng kính cửa sổ | Biết ai cộng vào mà để người khác y nguyên |
| Vector đối | Kính $\tfrac12$ đặt sau kính $2$ | Lấy lại những gì đã cộng |
| Chứng minh từ luật | Một lập luận cho mọi thế giới | Làm một lần, dùng khắp nơi |

## Thử nghĩ xem

1. Thế giới chỉ gồm đúng một vector, có thế giới nào như vậy chăng?
2. Oliver cải tiến cách nhân. Bây giờ nhân gì cậu cũng viết $0$ cho cả hai số: $5\cdot(3;2)=(0;0)$. Lần này những điều nào bị phạm?
3. Trong một thế giới nọ có vector $\mathbf v$ với $5\mathbf v=\mathbf 0$. Liệu $\mathbf v$ có thể khác $\mathbf 0$ chăng?

::: {.answers}
**Lời giải.** 1. Có, nếu đó là vector $\mathbf 0$. Khi ấy $\mathbf 0+\mathbf 0=\mathbf 0$ và $a\mathbf 0=\mathbf 0$, nên không gì ra khỏi thế giới, và điều nào cũng chỉ nói rằng $\mathbf 0=\mathbf 0$. Tập hợp rỗng thì không phải là thế giới, vì điều 4 đòi phải có một vector. 2. Vẫn chỉ điều 8. Ở các điều 7, 9 và 10, cả hai vế đều là $(0;0)$, chỉ có $1\cdot(3;2)=(3;2)$ là sai. 3. Không. Nhân hai vế với $\tfrac15$. Vế phải là $\tfrac15\mathbf 0=\mathbf 0$. Vế trái, theo điều 7 và điều 8, là $\tfrac15(5\mathbf v)=1\mathbf v=\mathbf v$. Vậy $\mathbf v=\mathbf 0$.
:::

## Ghi chú lịch sử

**Cuốn sách ra đời quá sớm.** Năm 1888, Giuseppe Peano, người dạy toán ở Turin, in một cuốn sách có các điều luật cho thứ mà ông gọi là hệ tuyến tính. Ông không nói các thành viên của hệ là gì. Ông chỉ viết "vật", và kể tên những ý tưởng trước đó đã dẫn đường cho mình, trong đó có ý tưởng của Hermann Grassmann từ năm 1844. Các điều luật ấy gần như y hệt bản treo trên cửa thư viện, và có một điều là $1a=a$, đúng điều mà Oliver gạch đi. Suốt nhiều năm, cuốn sách ít ai để ý. Đến năm 1920, luận án tiến sĩ của Stefan Banach lại xây những không gian như thế từ các điều luật. Peano cũng xếp các hàm số vào hàng những "vật" của mình, mà hàm số thì làm gì có đầu nhọn, cũng như bài hát vậy.

*Nguồn: "Abstract linear spaces" và "Giuseppe Peano", MacTutor History of Mathematics Archive.*
