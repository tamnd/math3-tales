---
title: Hỏi từng phần rồi nhân lại
form: 2
quote: "Cứ việc cắt theo đường chấm chấm. Nhưng hỏi tôi trước xem đường ấy nằm ở đâu."
by: "Số 12, nói với cậu bé cầm kéo"
---

Hôm thứ Ba, hàng người đợi trước phòng hồ sơ ước số dài đến nỗi người cuối hàng phải đứng dưới ao vịt. Đó là số 2520, nước ngập đến đầu gối, va li đội trên đầu, còn trên va li thì có một con vịt ngồi.

Trong các quầy chẳng ai vội. Khách lớn mở va li lớn, người thư ký xếp hết túi này đến túi khác để xem có những ước nào. Bà trưởng phòng đi đi lại lại trong đôi dép nỉ, vẻ mặt khổ sở, tất nhiên là khổ sở một cách thật khẽ.

Oliver đã nghĩ về chuyện này suốt đêm. Rắc rối nằm ở những vị khách nặng. Vậy thì phải cắt mỗi vị thành hai vị nhẹ, gửi hai nửa đến hai người thư ký, rồi ghép hai đáp số lại. Cậu đã mang theo cây kéo tỉa vườn.

![Hình 1. Hàng người đợi hôm thứ Ba. Oliver có một ý hay và một cây kéo.](figs/01-vi.svg)

Đó là một ý hay. Đó cũng là một ý dở, và phải đến trưa cậu mới biết lúc nào thì hay, lúc nào thì dở.

## Một nhát cắt trót lọt

Số 12 là vị đầu tiên chịu để cắt. Trong va li của 12 có các khối 2, 2 và 3. Oliver xếp hai khối 2 vào một va li nhỏ, khối 3 vào va li khác, thế là $12=4\cdot3$. Người thư ký thứ nhất xếp các túi của 4, gồm 1, 2 và 4. Người thứ hai xếp các túi của 3, gồm 1 và 3.

Rồi sao nữa? Một túi của 12 có thể chứa vài khối 2, và có thể thêm khối 3. Vậy đó là một túi của người thứ nhất trút chung với một túi của người thứ hai. Túi nào bên trái cũng ghép được với túi nào bên phải, cho nên số túi không phải là $3+2$ mà là $3\cdot2=6$. Đúng là đáp số của 12, mà chẳng ai phải mở chiếc va li lớn.

$$\tau(12)=\tau(4)\cdot\tau(3)=3\cdot2=6$$

Đó là lý do phải nhân chứ không cộng. Người có ba chiếc mũ và hai chiếc áo khoác thì có sáu cách ăn mặc để ra phố.

## Một nhát cắt hỏng

Oliver khoái chí quá, bèn cắt số 12 thêm lần nữa, nhân lúc kéo còn đang nóng. Lần này cậu lấy $12=2\cdot6$. Người thư ký của 2 báo có 2 túi, người thư ký của 6 báo có 4 túi, Oliver nhân lại và tuyên bố rằng 12 có 8 ước.

Số 12 tái mặt. Cả đời chưa bao giờ vị ấy có quá sáu ước.

![Hình 2. Mỗi ô là một túi của số ghi bên trái nhân với một túi của số ghi phía trên. Ở nửa trái, mỗi ước của 12 có mặt một lần. Ở nửa phải, các ước màu cam có mặt hai lần.](figs/02-vi.svg)

Nhìn hình thì rõ chuyện gì đã xảy ra. Khi cắt thành 2 và 6, trên bàn của cả hai người thư ký đều có khối 2. Túi 2 được xếp một lần khi người thứ nhất lấy khối 2, còn người kia không lấy gì. Người giữ phần 6 lại xếp túi 2 ấy thêm lần nữa. Trút chung vào rồi thì không ai biết khối 2 từ bàn nào tới. Túi 6 cũng bị đếm hai lần y như vậy. Với hai phần 4 và 3 thì không thể có chuyện đó: thấy khối 2 trong túi là biết nó từ bàn thứ nhất, thấy khối 3 là biết nó từ bàn thứ hai. Mỗi túi tự kể được mình đã xếp ra sao, nên chỉ được đếm một lần.

Nhát cắt hỏng không phải vì hai phần to hay nhỏ, mà vì cả hai phần có chung một số nguyên tố. Kéo chỉ được đi giữa hai số lạ nhau, tức hai số không chung thừa số nguyên tố nào. Sách vở gọi đó là hai số nguyên tố cùng nhau.

::: {.verse}
**Cậu bé cầm kéo**

| Mười hai bị cắt làm hai:
|     Hai bên trái, sáu bên ngoài, đếm xem.
| Hai rằng: "Hai túi đây em!"
|     Sáu rằng: "Bốn túi xếp thêm cạnh này!"
| Cậu reo: "Tám túi, hay thay!"
|     Mười hai thở ngắn thở dài mà than:
| "Khối hai đứng ở hai bàn,
|     Trộn vào một túi, hỏi han ích gì?
| Muốn cho khỏi lộn, nhớ ghi:
|     Hai theo một nhóm, ba thì nhóm riêng."
:::

## Một quy tắc có tên

Quầy nào cho phép cắt giữa hai số lạ nhau thì câu hỏi của quầy ấy là một **hàm nhân tính**. Nếu gọi hàm là $f$, điều đó có nghĩa: $f(1)=1$, và

$$f(m\cdot n)=f(m)\cdot f(n)\quad\text{khi }m\text{ và }n\text{ lạ nhau.}$$

Sao số 1 nhất định phải nhận đáp số 1? Vì 1 lạ với tất cả, nên lúc nào cũng cắt được $n=1\cdot n$, và khi ấy $f(n)=f(1)\cdot f(n)$. Chỉ cần có một $f(n)$ khác 0 là thừa số $f(1)$ buộc phải bằng 1.

Hai số phải lạ nhau, và trường hợp nhỏ nhất cho thấy bỏ điều kiện này thì hỏng ra sao. Số 4 có ba ước, trong khi $\tau(2)\cdot\tau(2)=4$. Có vài quầy dễ tính đến mức cắt thế nào cũng được, kể cả giữa hai khối giống nhau. Đó là những **hàm hoàn toàn nhân tính**. Ô cửa nhỏ thứ nhất, nơi ai đến cũng được trả lời 1, là một hàm như thế. Ô thứ hai, nơi trả cho mỗi số chính số ấy, cũng vậy. Cô thư ký đếm mọi khối rồi đóng dấu cộng hay trừ, tức hàm $\lambda$, cũng thuộc loại này: trút hai va li vào nhau thì không mất khối nào, mà lẻ thêm lẻ thành chẵn, đúng như trừ nhân trừ thành cộng.

## Những ngọn đèn trong bảng

Còn quầy thứ ba, có cắt được không? Quầy này hỏi trong các đèn từ 1 đến 12 có bao nhiêu đèn là của số lạ với 12. Số của đèn ấy không được chia hết cho 2, cũng không được chia hết cho 3. Lần này Alice không treo đèn thành vòng. Cô bé đặt từng số vào một bảng, theo số dư khi chia cho 4 và số dư khi chia cho 3.

![Hình 3. Các số từ 1 đến 12, xếp theo hai số dư. Cột có nền xanh khi số dư ấy lạ với 4, hàng có nền cam khi số dư ấy lạ với 3. Đèn sáng ở chỗ cột xanh gặp hàng cam.](figs/03-vi.svg)

Có 12 số cho 12 ô, và không ô nào phải chứa hai số. Bởi nếu hai số nằm chung một ô thì hiệu của chúng chia hết cho 4 và cho 3, tức là chia hết cho 12, mà từ 1 đến 12 thì không có chỗ cho một hiệu như thế. Một số có chẵn hay không, nhìn số dư khi chia cho 4 là biết. Có chia hết cho 3 hay không, nhìn số dư khi chia cho 3 là biết. Vậy các đèn sáng chính là chỗ 2 cột tốt giao với 2 hàng tốt, và $\varphi(12)=\varphi(4)\cdot\varphi(3)=2\cdot2=4$. Cái bảng ấy dùng được cho hai số lạ nhau $m$ và $n$ bất kỳ, với $m$ cột và $n$ hàng. Nếu $m$ và $n$ có chung một số nguyên tố, bảng sẽ có ô bỏ trống và có ô chen chúc.

Còn các con dấu? Nếu trên mỗi bàn các khối đều khác nhau, và hai bàn không có khối nào chung, thì tất cả đều khác nhau, và các dấu nhân với nhau. Nếu một bàn có hai khối giống nhau thì số $0$ của bàn ấy làm cả tích bằng $0$, đúng như phải thế. Vậy $\mu$ cũng là hàm nhân tính.

## Cắt đến khi không cắt được nữa

Một nhát đã tốt thì nhiều nhát càng tốt. Số 360 cắt được hai lần, và khi ấy mỗi va li chỉ còn một loại số nguyên tố: $360=8\cdot9\cdot5$. Đến đây kéo phải dừng. Thêm một nhát nữa là cắt vào giữa hai khối giống nhau.

![Hình 4. Va li của 360 chia làm ba phần. Trong mỗi hàng, ba đáp số nhẹ được nhân với nhau.](figs/04-vi.svg)

Như thế, muốn biết trọn một hàm nhân tính thì chỉ cần biết đáp số tại các **lũy thừa của số nguyên tố**: 2, 4, 8, ..., 3, 9, 27, ..., 5, 25, ... Phần còn lại chỉ là phép nhân. Mà với một lũy thừa như vậy thì câu hỏi nào cũng dễ, vì trong va li chỉ có một loại khối. Các ước của 8 là 1, 2, 4 và 8, tức là bốn ước. Các số lạ với 9 là mọi số từ 1 đến 9, trừ ra cứ ba số bỏ một, nên $\varphi(9)=9-3=6$.

Chỉ có tổng các ước là trông hơi vất vả. Phải cộng $1+2+4+8$ thật à? Bốn số thì cộng cũng được. Bốn mươi số thì đó là một cách buồn bã để tiêu hết buổi sáng. Alice vẽ cả hàng ra, rồi vẽ chính hàng ấy sau khi nhân đôi.

![Hình 5. Hàng S và hàng đã nhân đôi 2S. Các khối màu xám có mặt ở cả hai hàng.](figs/05-vi.svg)

Nhân đôi từng khối thì lại được gần như đúng hàng cũ. Chỉ mất số 1 ở đầu, và thêm số 16 ở cuối. Vậy hiệu của hai hàng là $16-1$. Mà hàng nhân đôi bớt đi một hàng thì còn đúng một hàng. Thế nên $1+2+4+8=15$. Với số 3 thì thế này: ba lần hàng ấy bớt đi một hàng là còn hai hàng, nên $1+3+9$ bằng một nửa của $27-1$, tức là $13$. Với số nguyên tố $p$, lấy $p$ hàng bớt đi một hàng, rồi chia cho $p-1$.

## Hình chữ nhật

Tổng các ước cũng cắt được, và lý do thì có thể lát ngay trên sàn nhà bằng gạch. Bà trưởng phòng chọn vị khách 72, tức là $8\cdot9$. Alice kẻ một hình chữ nhật. Cạnh trên cô chia thành các đoạn 1, 2, 4 và 8, là các túi của 8. Cạnh trái cô chia thành 1, 3 và 9, là các túi của 9.

![Hình 6. Mười hai ước của 72 là mười hai viên gạch. Số trên mỗi viên là diện tích của viên ấy. Hàng dưới cùng cao gấp 9 lần hàng trên cùng.](figs/06-vi.svg)

Mỗi viên gạch là một túi của 72, và diện tích của nó đúng bằng số ghi trên túi. Tất cả các viên gộp lại là tổng các ước. Nhưng hình chữ nhật thì chẳng bận tâm đến gạch: diện tích là cạnh này nhân cạnh kia, $15\cdot13=195$. Mười hai số được cộng xong chỉ bằng một phép nhân.

Bây giờ mới đến phần hay nhất. Các cạnh không nhất thiết phải chia theo chính những chiếc túi. Với mỗi túi $d$, Alice lấy đáp số của quầy thứ ba, tức là $\varphi(d)$. Với 1, 2, 4, 8 thì được 1, 1, 2, 4. Với 1, 3, 9 thì được 1, 2, 6. Viên gạch của ước $d$ có diện tích $\varphi(d)$, vì quầy thứ ba cho phép cắt. Và hai cạnh hóa ra dài 8 và 9.

![Hình 7. Vẫn mười hai ước ấy. Bây giờ các cạnh được chia theo các giá trị của φ, và cả hình chữ nhật có diện tích 72.](figs/07-vi.svg)

Đem số các số lạ của mọi ước của 72 cộng lại thì được đúng 72. Đây không phải chuyện tình cờ của riêng một số. Các túi của 8 góp $1+(2-1)+(4-2)+(8-4)$, phần sau lấy đi đúng thứ phần trước vừa đặt xuống, cho đến khi chỉ còn lại 8. Lũy thừa của số nguyên tố khác cũng thế, rồi hình chữ nhật lo nốt phần còn lại. Vậy với bất kỳ số $n$ nào, các giá trị $\varphi(d)$ tại mọi ước $d$ của $n$ có tổng bằng $n$.

Đằng sau cả hai hình chữ nhật là một quy tắc. Lấy một hàm nhân tính $f$ bất kỳ, rồi hỏi tổng của $f(d)$ theo mọi ước $d$ của $n$. Đó là một câu hỏi mới, tức là một hàm mới. Hàm mới lại nhân tính, vì các viên gạch của $m\cdot n$ luôn ghép thành một hình chữ nhật, một cạnh là các túi của $m$, cạnh kia là các túi của $n$.

## Quầy nào cho cắt?

| Quầy | Cắt giữa hai số lạ nhau | Cắt giữa hai số bất kỳ |
|---|---|---|
| $\tau$, $\sigma$, $\varphi$, $\mu$ | nhân | hỏng |
| $\lambda$ và ba ô cửa nhỏ | nhân | nhân |
| $\omega$, số loại | cộng | hỏng |
| $\Omega$, số khối | cộng | cộng |
| $\Lambda$, chỉ một loại | hỏng | hỏng |

Hai cái chuông có lối riêng. Trút hai va li lạ nhau vào nhau thì chuông reo hết phần người này rồi reo tiếp phần người kia. Những số đếm như thế thì cộng. Còn $\Lambda$ thì hoàn toàn không dùng kéo được: nghe được 2, nghe được 3, nhưng gặp 6 lại trả lời $0$. Bởi vậy hãy xem câu hỏi trước, rồi hẵng đem kéo ra.

Hàng người đợi bắt đầu nhúc nhích. Trên bàn các thư ký giờ có một danh sách đáp số tại lũy thừa của các số nguyên tố.

| Lũy thừa | Các túi | $\tau$ | $\sigma$ | $\varphi$ |
|---:|---|---:|---:|---:|
| 4 | 1, 2, 4 | 3 | 7 | 2 |
| 8 | 1, 2, 4, 8 | 4 | 15 | 4 |
| 9 | 1, 3, 9 | 3 | 13 | 6 |
| 5 | 1, 5 | 2 | 6 | 4 |
| 7 | 1, 7 | 2 | 8 | 6 |

Ai đến nữa cũng chỉ cần vài phép nhân với các số trong danh sách này. Khi 360 quay lại, một người thư ký thấy trong sổ đã có 72 với tổng 195, và 5 với tổng 6. Ông viết 1170 mà không phải mở gì cả. Máy tính cần đáp số của mọi số đến một triệu cũng làm như vậy: tách mỗi số thành một số nhỏ hơn đã gặp rồi và một số nguyên tố.

Nhưng có một vị khách mà cây kéo đành chịu. Số 8633 đứng trước quầy rất lâu, và không ai nhìn ra chỗ cắt. Số ấy bằng $89\cdot97$. Ai biết điều này thì có đáp số trong nháy mắt, ai không biết thì phải đi tìm. Nếu hai số nguyên tố dài vài trăm chữ số, cuộc tìm kiếm sẽ kéo dài hơn tuổi thọ của cả phòng hồ sơ. Người ta giữ bí mật cho thư từ bằng chính cách đó.

## Con đường đã đi

![Hình 8. Từ một nhát cắt trong số 12 đến quy tắc cho mọi số.](figs/08-vi.svg)

Năm giờ chiều, số 2520 lên tới quầy, tất còn ướt sũng. Vị ấy được cắt thành 8, 9, 5 và 7, và xong việc trong một phút. Con vịt đi bộ về nhà. Oliver được phép treo cây kéo lên một chiếc đinh trong phòng, và cạnh chiếc đinh có tấm thẻ:

::: {.verse}
**Cách dùng cây kéo này**

| Anh em cùng một số,
| Xin đừng cắt lìa nhau.
| Hai loại không quen biết
| Thì cắt, chẳng ai đau.
|
| Hỏi bên này, bên nọ,
| Rồi nhân lại là xong:
| Mỗi túi đi một lượt,
| Chẳng sót, cũng chẳng chồng.
|
| Riêng hai chuông thì cộng,
| Quầy sáu thì chịu thôi.
| Xong việc, treo lên đó,
| Kéo cũng cần nghỉ ngơi.
:::

Vị khách cuối cùng trong ngày là số 28. Vị ấy được cắt thành 4 và 7, và quầy thứ hai viết $7\cdot8=56$. Người thư ký nhìn con số, nhìn vị khách, rồi lại nhìn con số. Vì 56 đúng bằng hai lần 28. Một trong các ước của 28 là chính 28, nên tất cả các ước còn lại, $1+2+4+7+14$, cũng phải cộng lại thành 28. Một con số có thể bằng chính tổng của mình được sao?

## Bí mật toán học

> **Định nghĩa.** Hàm số học $f$ là **hàm nhân tính** nếu $f(1)=1$ và $f(mn)=f(m)f(n)$ mỗi khi $\gcd(m,n)=1$. Hàm $f$ là **hoàn toàn nhân tính** nếu $f(1)=1$ và đẳng thức ấy đúng với mọi $m$ và $n$.
>
> **Chỉ cần lũy thừa của số nguyên tố.** Nếu $n=p_1^{a_1}\cdots p_r^{a_r}$ với các số nguyên tố khác nhau thì $f(n)=f(p_1^{a_1})\cdots f(p_r^{a_r})$.
>
> **Ước của một tích.** Nếu $\gcd(m,n)=1$, mỗi ước của $mn$ viết được theo đúng một cách thành $d_1d_2$ với $d_1\mid m$ và $d_2\mid n$.
>
> **Lấy tổng vẫn nhân tính.** Nếu $f$ là hàm nhân tính thì $F(n)=\displaystyle\sum_{d\mid n}f(d)$ cũng thế.
>
> **Giá trị.** $\tau(p^a)=a+1$, $\ \sigma(p^a)=\dfrac{p^{a+1}-1}{p-1}$, $\ \varphi(p^a)=p^a-p^{a-1}$ với $a\ge1$.
>
> **Tổng các giá trị của $\varphi$.** $\displaystyle\sum_{d\mid n}\varphi(d)=n$.

Cách đọc: $\gcd(m,n)$ là ước chung lớn nhất, và $\gcd(m,n)=1$ nghĩa là $m$ và $n$ nguyên tố cùng nhau, hay lạ nhau. Lũy thừa $p^a$ là chiếc va li có $a$ khối $p$. Chữ $F$ hoa là hàm mới, cộng các đáp số của hàm cũ $f$ theo mọi ước $d$ của $n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm nhân tính | Mỗi bàn góp một túi | Ghép đáp số lớn từ các đáp số nhỏ |
| Hai phần lạ nhau | Khối 2 đến từ hai bàn | Biết chỗ nào được cắt |
| Lũy thừa của số nguyên tố | Va li chỉ có một loại khối | Những đáp số duy nhất phải tính |
| Tổng một hàng | Hàng ban đầu và hàng nhân đôi | Cộng $1+p+\cdots+p^a$ trong một lần |
| Tổng theo các ước | Hình chữ nhật lát gạch | Tạo hàm nhân tính mới |
| $\sum\varphi(d)=n$ | Hai cạnh 8 và 9 | Kiểm tra một danh sách số lạ |

## Thử nghĩ xem

1. Từ hai va li nhẹ, hãy tìm số ước, tổng các ước và số các số lạ của $200=8\cdot25$.
2. Oliver cắt $36=6\cdot6$ rồi bảo 36 có $4\cdot4=16$ ước. Cắt thế nào mới đúng, và đáp số là bao nhiêu?
3. Một người thư ký mới viết cho mỗi vị khách tích của các số 2, trong va li có bao nhiêu loại số nguyên tố thì lấy bấy nhiêu số 2. Vậy 1 nhận 1, 12 nhận 4 và 30 nhận 8. Ở quầy này có được cắt giữa hai số lạ nhau không? Có được cắt ở mọi chỗ không?

::: {.answers}
**Lời giải.** 1. Với 8, ba đáp số là 4, 15 và 4. Với 25, ba đáp số là 3, $1+5+25=31$ và $25-5=20$. Vậy 200 có 12 ước, tổng các ước là $15\cdot31=465$, và có 80 số lạ. 2. $36=4\cdot9$, và $3\cdot3=9$ ước. Với cách cắt $6\cdot6$, bàn nào cũng có 2 và có 3. 3. Giữa hai số lạ nhau thì được: số loại cộng lại, nên các số 2 nhân với nhau. Ở mọi chỗ thì không: 4 chỉ có một loại nên nhận 2, còn $2\cdot2$ lại cho 4.
:::

## Ghi chú lịch sử

**Một lập phương và các ước nhỏ hơn.** Ngày 3 tháng 1 năm 1657, Pierre de Fermat ra một bài toán cho các nhà toán học khác. Hãy tìm một số lập phương mà cộng thêm mọi ước nhỏ hơn của nó thì thành một số chính phương. Ông cho ví dụ $7^3=343$: tổng $1+7+49+343$ là $400=20^2$. Thoạt đầu John Wallis trả lời rằng số 1 là được. Frenicle sửng sốt vì những người có kinh nghiệm mà lại đem số 1 ra làm lời giải, đã thế còn đến lần thứ ba. Khi ấy Wallis mới bắt tay vào việc. Ông lập bảng tổng các ước cho lập phương của từng số nguyên tố dưới 100, rồi tìm trong đó những tích là số chính phương. Làm được vậy là nhờ tổng các ước cho phép cắt giữa hai số lạ nhau.

*Nguồn: L. E. Dickson, "History of the Theory of Numbers", tập 1, 1919, chương II, trang 54 và 55.*
