---
title: Hai thợ bện, một sợi dây
form: 2
quote: "Sợi dây của ông nhà tôi giống hệt sợi của tôi. Tôi không ưa nó chính là vì thế."
by: "Người thợ bện ở xưởng bên trái"
---

Từ hôm thứ Ba, quân xe trắng là một cái cối xay tiêu. Quân xe thật đã rơi xuống sông trong một pha tấn công nóng vội, mà giáo sư Abel và bà Fenoth, người lái đò, thì vẫn phải xoay xở chơi cho xong ván cờ. "Đấy đâu phải quân xe," Oliver nói. Bà Fenoth đẩy cái cối đi thẳng năm ô và ăn một quân tượng. Nó đi như xe, bà bảo, ăn như xe, và cũng bị ăn như xe. Còn đòi gì ở một quân xe nữa?

Thư từ để ngay cạnh bàn cờ. Sợi dây mới vẫn nằm trong thùng trên bờ. Đến lúc này ai cũng biết trên dây có một vạch đúng ở cánh cổng, nhưng bà Fenoth chưa chịu căng dây lên, khi bà còn chưa rõ mình treo khách vào cái gì. Thế nên vẫn chưa có ai cập bến. Tuần trước, Oliver đã viết cho xưởng bện dây, hỏi họ lấy gì mà làm ra các điểm trên dây, tất cả các điểm, kể cả những điểm không phải phân số.

Có hai lá thư trả lời. Hai người thợ bện là vợ chồng, và họ làm ở hai xưởng riêng, vì đúng chuyện này mà họ không nhất trí được với nhau. Sợi dây trong thùng là của bà vợ, ở xưởng bên trái. Ông chồng, ở xưởng bên phải, gửi tới thêm một thùng nữa, trong có sợi dây do ông bện. Người nào cũng viết rằng điểm của người kia chẳng phải là điểm.

Ai đúng đây?

![Hình 1. Bàn cờ, trong lúc hai lá thư nằm chờ. Cái cối xay tiêu đứng thay quân xe và đi như quân xe.](figs/01-vi.svg)

## Xưởng bên trái: một đống là một điểm

Cả hai xưởng chỉ có một thứ sợi để bện, đó là các phân số. Dùng phân số thì họ thạo lắm. Bà thợ ở xưởng bên trái viết: "Ở cánh cổng không có phân số, nên tôi chẳng có gì mà cầm. Nhưng đưa tôi phân số nào, tôi cũng nói được nó có nằm trước cổng hay không. Tôi quét hết những phân số nằm trước cổng thành một đống. Đống ấy chính là điểm đó."

Số ở cánh cổng có bình phương bằng $2$, nên đống của bà gồm mọi phân số $q$ có $q\le0$ hoặc $q^2<2$. Trong đống có $-5$, $1$, $1{,}4$ và $1{,}41$. Không có $1{,}5$ và $1{,}42$. Lời mô tả này không nhắc gì đến $\sqrt2$, vậy mà ngoài điểm ấy ra, không điểm nào có đúng những phân số này đứng trước.

"Đống thì đâu phải là điểm," Oliver nói. "Điểm thì phải nằm *ở đó*." Cậu nhìn cái cối xay tiêu và im lặng một lúc.

Không phải đống gì cũng được. Trên cửa xưởng bên trái có đóng ba quy tắc:

1. Đống không rỗng, và cũng không phải là tất cả các phân số.
2. Đã có một phân số trong đống thì mọi phân số đứng trước nó cũng ở trong đống.
3. Đống không có phân số cuối cùng.

Một đống như thế gọi là một **lát cắt Dedekind**, vì nó cắt các phân số làm hai: những phân số đứng trước và phần còn lại. Quy tắc thứ ba trông như một ý thích trái khoáy. Hãy xét điểm $1$. Có thể quét mọi phân số đứng trước $1$, mà cũng có thể quét thêm cả số $1$. Thế thì một điểm có hai đống, và người khách ở đó nhận hai tờ hóa đơn. Quy tắc ấy bỏ đống thứ hai đi.

| Đống | Có phải lát cắt không? | Điểm của nó |
|---|---|---|
| mọi $q<1$ | phải | $1$ |
| mọi $q\le1$ | không, $1$ là phân số cuối cùng | |
| chỉ có $\frac12$ và $\frac34$ | không, thiếu những phân số đứng trước | |
| mọi $q\le0$, và mọi $q$ có $q^2<2$ | phải | $\sqrt2$ |

![Hình 2. Hai lát cắt. Chấm càng to thì mẫu số càng nhỏ, và phân số thì nhiều hơn số chấm rất xa. Ở trên, phần còn lại bắt đầu từ phân số 1. Ở dưới, phần còn lại không có phân số đầu tiên.](figs/02-vi.svg)

## Đống thì làm việc được không?

Oliver chỉ chịu tin cái cối xay tiêu khi nó ăn quân tượng. Vậy ta cũng thử xem các đống làm được những gì.

*Điểm nào đứng trước?* So hai đống với nhau. Đống nào nằm gọn trong đống kia thì điểm của nó đứng trước. Phân số nào đứng trước $1$ thì cũng đứng trước $\sqrt2$. Còn $1{,}2$ chỉ có trong đống thứ hai. Vậy $1$ đứng trước $\sqrt2$.

*Tổng là gì?* Lấy từng phân số của đống thứ nhất cộng với từng phân số của đống thứ hai. Ta thử với đống của $\frac12$ và đống của $\frac13$. Một số bé hơn $\frac12$ cộng với một số bé hơn $\frac13$ thì được tổng bé hơn $\frac56$. Ngược lại, phân số nào bé hơn $\frac56$ cũng là một tổng như thế. Chẳng hạn $0{,}8$ còn kém $\frac56$ đúng $\frac1{30}$. Chia đôi phần còn kém, rồi bớt mỗi bên một nửa: $\frac{29}{60}+\frac{19}{60}=0{,}8$. Vậy tổng là đống của $\frac56$, đúng như ta mong.

Nhưng câu hỏi lớn là quy tắc thứ mười hai, tiên đề về tính đầy đủ. Quy tắc ấy nói về một nhóm điểm, ít nhất là một điểm. Giả sử có một điểm mà cả nhóm không ai vượt qua. Khi đó, trong những điểm như vậy phải có điểm đầu tiên. Cho đến nay ta mới chỉ thấy điều này viết trên tấm bảng. Ta đành tin rằng ở đâu đó có một sợi dây theo đúng quy tắc. Bây giờ mỗi điểm là một đống. Vậy tìm điểm đầu tiên ấy bằng cách nào?

Đổ tất cả chung một đống.

![Hình 3. Đống trước nằm trong đống sau. Đổ tất cả chung một đống thì được điểm đầu tiên mà không điểm nào vượt qua.](figs/03-vi.svg)

Ta kiểm tra lại xem. Đống lớn có phải lát cắt không? Nó không rỗng. Nó cũng không phải là tất cả các phân số, vì mọi đống đã cho đều nằm trong đống của cái điểm không ai vượt qua. Đống lớn đã chứa phân số nào thì chứa mọi phân số đứng trước nó. Và đống lớn không có phân số cuối cùng: phân số nào trong đó cũng lấy từ một đống đã cho, mà trong đống ấy có sẵn một phân số đứng sau nó nữa. Vậy đống lớn là một điểm.

Không điểm nào đã cho vượt qua điểm ấy, vì đống của chúng đều nằm trong đống lớn. Thế nó có phải là điểm *đầu tiên* như vậy không? Lấy một điểm bất kỳ mà không ai vượt qua. Đống của điểm này chứa mọi đống đã cho, nên chứa cả đống lớn. Vậy nó không thể đứng trước đống lớn.

Xong. Với sợi dây cũ, điều này phải viết hẳn vào đơn đặt hàng. Ở xưởng bên trái, chỉ cần dọn dẹp là có. Oliver đếm số dòng. Cậu tưởng phải dài hơn.

::: {.verse}
**Cối xay tiêu**

| Xe rơi xuống nước mất rồi,
| Cối xay tiêu được ra ngồi thế chân.
| Đi ngang đi dọc chuyên cần,
| Ăn luôn quân tượng đứng gần bên sông.
| Vua đen tái mặt, hết mong,
| Hậu thì đỏ mặt đứng trông ngỡ ngàng.
| Hắt hơi một tiếng vang vang,
| Bà hô "Chiếu hết!" nhẹ nhàng như không.
| Cối xay thắng trận, thỏa lòng,
| Xin từ nay khỏi chung vòng muối tiêu.
:::

## Xưởng bên phải: một dãy là một điểm

"Nhà tôi," ông thợ ở xưởng bên phải viết, "quét nhà rồi gọi đó là dây. Còn tôi thì đi." Ông đưa ra một dãy phân số tiến sát dần tới cánh cổng: $1$, $1{,}4$, $1{,}41$, $1{,}414$, cứ thế mãi, mỗi lần thêm một chữ số.

Ông không thể nói rằng chúng đến gần cánh cổng, vì ở đó không có phân số, mà ông thì chưa có gì khác. Thế là ông nói mà không nhắc đến cánh cổng: chúng đến gần *nhau*. Bạn cứ cho một khoảng cách, chẳng hạn $0{,}01$. Từ $1{,}41$ trở đi, hai số hạng bất kỳ của dãy cách nhau chưa tới chừng ấy. Bạn cho khoảng cách bé hơn thì chỉ việc bắt đầu muộn hơn. Một dãy như thế gọi là **dãy Cauchy**.

Có điều cùng về một cánh cổng mà có biết bao dãy.

| Số hạng | Từ phía dưới | Từ phía trên | Hiệu |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 1,4 | 1,5 | 0,1 |
| 3 | 1,41 | 1,42 | 0,01 |
| 4 | 1,414 | 1,415 | 0,001 |

![Hình 4. Hai dãy phân số thuộc về cùng một điểm. Mỗi đường là một phần mười của đường trên nó, phóng to mười lần. Hiệu của hai dãy dần về 0.](figs/04-vi.svg)

Nếu mỗi dãy là một điểm thì một người khách lại nhận hai tờ hóa đơn. Vì vậy ông thợ buộc các dãy lại thành bó. Hai dãy thuộc cùng một bó nếu hiệu của chúng dần về $0$, nghĩa là bạn cho khoảng cách nào thì từ một lúc nào đó hiệu ấy cũng luôn bé hơn thế. Một điểm là cả một bó.

Muốn cộng hai điểm, ta lấy ở mỗi bó một dãy rồi cộng từng số hạng. Ta thử cộng một phần ba với hai phần ba, một lần bằng các dãy từ phía dưới, một lần bằng các dãy từ phía trên.

| Một dãy của $\frac13$ | Một dãy của $\frac23$ | Tổng |
|---|---|---|
| 0,3; 0,33; 0,333 | 0,6; 0,66; 0,666 | 0,9; 0,99; 0,999 |
| 0,4; 0,34; 0,334 | 0,7; 0,67; 0,667 | 1,1; 1,01; 1,001 |

Hai tổng là hai dãy khác nhau. Nhưng hiệu của chúng là $0{,}2$, $0{,}02$, $0{,}002$ v.v., nên chúng thuộc cùng một bó, và bó này là điểm $1$. Lần nào cũng vậy. Nếu ta đổi sang dãy khác trong cùng một bó, thì mỗi số hạng của tổng chỉ thay đổi nhiều nhất bằng hai hiệu nhỏ cộng lại, mà cả hai đều dần về $0$. Vậy lấy dãy nào trong bó cũng được.

Còn điểm nào đứng trước? Dãy $0{,}9$, $0{,}99$, $0{,}999$ lúc nào cũng thấp hơn dãy $1$, $1$, $1$, vậy mà cả hai vẫn là một điểm, vì khoảng hở cứ khép lại. Thế nên ông thợ đòi chặt hơn. Một điểm chỉ đứng trước nếu từ một số hạng nào đó, dãy của nó luôn thấp hơn dãy kia một khoảng cố định, chẳng hạn luôn thấp hơn ít nhất $0{,}01$.

Quy tắc thứ mười hai ở đây cũng đúng. Ta bắt đầu với hai phân số: một phân số đã bị một điểm trong nhóm vượt qua, và một phân số không ai vượt qua. Chia đôi khúc dây ở giữa, giữ lại nửa nào vẫn còn như thế, rồi cứ thế mãi. Các đầu trái làm thành một dãy, các đầu phải làm thành một dãy, và cả hai thuộc cùng một bó. Bó này là điểm đầu tiên không ai vượt qua. Kiểm tra điều ấy mất công hơn là đổ chung một đống. Bù lại, cách này dùng được ở bất cứ đâu có thể nói hai thứ cách nhau bao xa, kể cả khi chẳng có trước cũng chẳng có sau, như các điểm trên một tấm bản đồ.

## Một sợi dây

| | Xưởng bên trái | Xưởng bên phải |
|---|---|---|
| Một điểm là | một đống phân số | một bó các dãy phân số |
| Đứng trước nghĩa là | nằm gọn trong đống kia | từ lúc nào đó luôn thấp hơn một khoảng cố định |
| Tổng | từng phân số với từng phân số | số hạng nào với số hạng ấy |
| Quy tắc thứ mười hai | đổ chung một đống | chứng minh dài hơn |

Thế là có hai sợi dây, mà các điểm trên đó trông chẳng giống nhau chút nào. Đống đâu phải là bó. Bà Fenoth có phải chọn không?

Alice đặt hai sợi cạnh nhau, trong đầu thôi, vì dây dài lắm. Vạch $0$ đi với vạch $0$, vạch $1$ đi với vạch $1$. Muốn tổng khớp với tổng thì $1+1$ phải đi với $1+1$, và một nửa phải đi với một nửa. Vậy các phân số chỉ có một cách ghép.

Còn những điểm khác thì sao? Lấy một điểm $x$ trên sợi bên trái. Gom tất cả các phân số đứng trước nó. Tìm đúng những phân số ấy trên sợi bên phải. Ở đó chúng không chạy xa mãi, nên theo quy tắc thứ mười hai có một điểm đầu tiên mà không phân số nào trong đám vượt qua. Ta ghép điểm này với $x$. Hai điểm khác nhau được ghép với hai điểm khác nhau, vì giữa hai điểm luôn có một phân số, đứng trước điểm này mà không đứng trước điểm kia. Trên sợi bên phải cũng không điểm nào bị bỏ sót, vì từ phải sang trái ta làm y như vậy. Tổng cũng khớp, vì các phân số đứng trước một tổng được làm ra từ các phân số đứng trước hai số hạng.

![Hình 5. Hai sợi dây đặt cạnh nhau. Phân số đi với phân số, và chúng kéo theo mọi điểm khác.](figs/05-vi.svg)

Vậy hai sợi dây nào cùng theo đúng mười hai quy tắc thì chỉ là một sợi, có khác thì khác tên các vạch. Bạn có thể cộng trên sợi này và đọc kết quả trên sợi kia. Thế một số thực *thật ra* làm bằng gì? Bạn thử hỏi câu ấy về quân xe xem. Có quân xe được tiện ra để chơi cờ, có quân xe đến hôm thứ Hai vẫn còn xay tiêu. Một con số là những gì nó làm được trên bàn cờ, và mười hai quy tắc đã nói hết những điều ấy.

Ai tính toán cũng thấy tiện. Một chương trình có thể giữ các số dưới dạng dãy, một chứng minh có thể nói bằng lát cắt, mà không ai phải dịch định lý nào cả.

## Con đường đã đi

![Hình 6. Then sắt đi qua cả hai vòng. Với sợi dây nào cũng vậy.](figs/06-vi.svg)

"Thế thì căng cả hai," bà Fenoth nói, "lần lượt từng sợi." Lúc sợi dây của xưởng bên trái căng xong trên sông thì trời đã gần tối. Răng sắt rơi vào cái vạch có bình phương bằng $2$. Vòng sắt trên đò và vòng sắt trên cổng nằm thẳng hàng. Bà Fenoth đẩy then. Then lọt. Họ tháo dây ra, loay hoay buộc một hồi, rồi sợi dây của xưởng bên phải cũng căng xong. Then lại lọt. Con đò xưa nay việc gì cũng có quy định, chỉ trừ việc cập bến, nay đã cập bến.

![Hình 7. Từ hai cách bện đến một sợi dây.](figs/07-vi.svg)

Chẳng ai biết trong dịp như thế thì nên nói gì. Alice bèn đọc lên mấy câu.

::: {.verse}
**Cập bến**

| Đi từng nửa, một phần ba,
| Đi từng chữ số, tưởng là tới nơi.
| Tới nơi còn kém, trời ơi,
| Kém bằng sợi tóc, then thời nằm trơ.
| Dây đầy những vạch, nào ngờ
| Một nơi không vạch, đò chờ giữa sông.
| Tối nay then sắt lọt vòng,
| Hai người thợ bện, một lòng một dây.
| Đèn treo bên bến, ai hay
| Cả đời đò mới có ngày tới nơi.
:::

Oliver là người bước lên bờ sau cùng. Cậu vẫn nghĩ về ông thợ ở xưởng bên phải, người đi mãi mà không có bước cuối, vậy mà chuyến đi của ông lại là một điểm. "Chúng đến gần mãi, gần mãi," lá thư viết như thế. Viết thì nhanh. Nhưng nói câu ấy ra thì chính xác là ta hứa điều gì?

## Bí mật toán học

> **Lát cắt Dedekind.** Một tập $\alpha$ gồm các số hữu tỉ là một lát cắt nếu (1) nó không rỗng và khác $\mathbb Q$, (2) hễ chứa $p$ thì nó chứa mọi số hữu tỉ $q<p$, và (3) nó không có phần tử lớn nhất. Có thể định nghĩa **số thực** là một lát cắt.
>
> **Thứ tự và tổng.** $\alpha<\beta$ nghĩa là $\alpha$ nằm trong $\beta$ và khác $\beta$. $\alpha+\beta$ là tập mọi số $p+q$ với $p$ thuộc $\alpha$ và $q$ thuộc $\beta$.
>
> **Tính đầy đủ.** Nếu một tập các lát cắt không rỗng và bị chặn trên thì cận trên đúng của nó là hợp của tất cả các lát cắt ấy.
>
> **Dãy Cauchy.** Cũng có thể định nghĩa số thực là một lớp các dãy Cauchy gồm những số hữu tỉ. Hai dãy thuộc cùng một lớp nếu hiệu của chúng dần về $0$.
>
> **Tính duy nhất.** Nếu $F$ và $G$ là hai trường sắp thứ tự đầy đủ thì có đúng một cách ghép mọi phần tử của $F$ với mọi phần tử của $G$ sao cho tổng, tích và thứ tự được giữ nguyên.

Cách đọc các ký hiệu: $\mathbb Q$ là tập các số hữu tỉ, tức là các phân số. $\alpha$ và $\beta$, đọc là "an-pha" và "bê-ta", chỉ các lát cắt. Hợp của nhiều tập chứa mọi thứ có mặt trong ít nhất một tập.

Một số hữu tỉ $r$ xuất hiện trong các lát cắt dưới dạng $r^*$, tập mọi số hữu tỉ $q<r$. Vậy trong các số mới có một bản sao của các số cũ.

Với tích thì phải để ý đến dấu. Ngay cả khi hai lát cắt đều dương, tập mọi tích $pq$ cũng không dùng được, vì lát cắt nào cũng chứa những số âm rất xa $0$, và hai số như thế có tích rất lớn. Với hai lát cắt dương, ta chỉ nhân các phần tử dương với nhau rồi thêm mọi số hữu tỉ $\le0$. Các trường hợp khác được đưa về trường hợp này. Sau đó còn phải kiểm tra lần lượt mười một quy tắc về tổng, tích và thứ tự. Việc này dài, và ở đây ta chưa làm.

Lát cắt và lớp các dãy là hai chứng minh rằng có một trường sắp thứ tự đầy đủ, miễn là đã có các số hữu tỉ. Tính duy nhất nói rằng chọn cách nào cũng như nhau. Vì vậy từ nay ta chỉ viết $\mathbb R$ và chỉ dùng mười hai quy tắc. Mathlib, một bộ sưu tập lớn những kết quả toán học đã được máy tính kiểm tra, xây dựng $\mathbb R$ từ các dãy Cauchy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Lát cắt Dedekind | Một đống gồm mọi phân số đứng trước | Làm ra một số từ những gì đang có |
| Không có phân số cuối cùng | Mỗi người khách một tờ hóa đơn | Một điểm, một đống |
| $\sup$ là hợp | Đổ chung một đống | Chứng minh quy tắc thứ mười hai |
| Dãy Cauchy | Một dãy có các số hạng đến gần nhau | Nói về đích khi chưa có đích |
| Chỉ có một $\mathbb R$ | Cối xay tiêu làm quân xe | Dùng quy tắc mà quên chuyện sợi |

## Thử nghĩ xem

1. Tập mọi số hữu tỉ $q$ có $q^2<2$ có phải là lát cắt không? Nếu không thì sai quy tắc nào?
2. Đổ các đống của $1-\frac1n$, với $n=1,2,3$ v.v., chung một đống. Ta được lát cắt nào? Số $1$ có ở trong đó không?
3. Dãy $0{,}9$; $0{,}99$; $0{,}999$ và dãy $1$; $1$; $1$ có thuộc cùng một bó không?

::: {.answers}
**Lời giải.** 1. Không. Sai quy tắc 2: $0$ ở trong tập, còn $-2$ thì không, dù nó đứng trước. Vì vậy đống của $\sqrt2$ lấy thêm mọi $q\le0$. 2. Đó là lát cắt của $1$. Mỗi $q<1$ đều bé hơn $1-\frac1n$ với một số $n$ đủ lớn nào đó, nên có mặt trong một đống. Số $1$ không ở đống nào, nên cũng không ở trong hợp. 3. Có. Các hiệu là $0{,}1$; $0{,}01$; $0{,}001$ v.v., chúng dần về $0$. Vậy cả hai dãy đều là số $1$.
:::

## Ghi chú lịch sử

**Một ý tưởng có ghi ngày.** Mùa thu năm 1858, Richard Dedekind bắt đầu dạy ở trường Polytechnikum tại Zürich. Lần đầu tiên ông phải dạy giải tích, và ông nghĩ xem nên dạy thế nào. Về sau ông kể rằng ý tưởng về lát cắt đến với ông ngày 24 tháng 11 năm 1858: mỗi số thực chia các phân số thành phần bé hơn nó và phần lớn hơn nó (nếu chính nó là phân số thì xếp vào bên nào cũng được), vậy có thể lấy chính cách chia ấy làm con số. Mãi đến năm 1872 ông mới công bố, khi thấy những người khác sắp cho in cách làm của họ. Cách dùng dãy thì đã xuất hiện năm 1869, trong một bài báo của Charles Méray. Nếu một dãy phân số không tiến sát tới một phân số nào, ông gán cho nó một "giới hạn giả tưởng".

*Nguồn: J. J. O'Connor và E. F. Robertson, "Richard Dedekind" và "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
